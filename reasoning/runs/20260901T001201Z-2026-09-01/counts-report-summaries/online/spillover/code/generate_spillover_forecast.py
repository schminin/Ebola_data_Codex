#!/usr/bin/env python3
"""Generate and validate the 2026-09-01 population-level spillover forecast."""

from __future__ import annotations

import csv
from math import prod
from pathlib import Path

FORECAST_DATE = "2026-09-01"
ANCHOR_DATE = "2026-08-28"
SOURCE_COUNTRIES = "DRC;Uganda"
HORIZONS = [
    ("+1", "2026-09-06", 9),
    ("+2", "2026-09-13", 16),
    ("+3", "2026-09-20", 23),
    ("+4", "2026-09-27", 30),
]

# Structured judgemental priors: cumulative P(observed event) by Sunday horizon.
# Values combine current source activity, direct corridor proximity, historical
# importation precedent, and documented countermeasures; they are not case forecasts.
CURVES = {
    "Republic of the Congo": {
        "imported_case": [0.01, 0.02, 0.04, 0.05],
        "local_transmission": [0.01, 0.01, 0.01, 0.02],
    },
    "Central African Republic": {
        "imported_case": [0.02, 0.04, 0.06, 0.08],
        "local_transmission": [0.01, 0.02, 0.03, 0.04],
    },
    "South Sudan": {
        "imported_case": [0.04, 0.07, 0.10, 0.14],
        "local_transmission": [0.01, 0.02, 0.04, 0.06],
    },
    "Rwanda": {
        "imported_case": [0.03, 0.05, 0.08, 0.11],
        "local_transmission": [0.01, 0.02, 0.03, 0.05],
    },
    "Burundi": {
        "imported_case": [0.02, 0.04, 0.06, 0.09],
        "local_transmission": [0.01, 0.01, 0.02, 0.04],
    },
    "Tanzania": {
        "imported_case": [0.02, 0.03, 0.05, 0.08],
        "local_transmission": [0.01, 0.01, 0.02, 0.03],
    },
    "Zambia": {
        "imported_case": [0.01, 0.02, 0.03, 0.04],
        "local_transmission": [0.01, 0.01, 0.01, 0.02],
    },
    "Angola": {
        "imported_case": [0.01, 0.01, 0.02, 0.03],
        "local_transmission": [0.01, 0.01, 0.01, 0.01],
    },
    "Kenya": {
        "imported_case": [0.01, 0.02, 0.03, 0.04],
        "local_transmission": [0.01, 0.01, 0.01, 0.02],
    },
}


def aggregate(event: str, horizon_index: int) -> float:
    """Approximate P(any neighbour), assuming independent marginal events."""
    return 1.0 - prod(1.0 - values[event][horizon_index] for values in CURVES.values())


def validate(rows: list[dict[str, str]]) -> None:
    assert len(rows) == (len(CURVES) + 1) * 2 * 4
    assert list(rows[0]) == [
        "forecast_date", "anchor_date", "days_from_anchor", "source_countries",
        "neighbour_country", "event", "horizon", "horizon_date", "probability",
    ]
    for country, values in CURVES.items():
        for index in range(4):
            imported = values["imported_case"][index]
            local = values["local_transmission"][index]
            assert 0 <= local <= imported <= 1, (country, index)
        for event in ("imported_case", "local_transmission"):
            assert values[event] == sorted(values[event]), (country, event)
    for event in ("imported_case", "local_transmission"):
        for index in range(4):
            marginals = [v[event][index] for v in CURVES.values()]
            any_probability = round(aggregate(event, index), 2)
            assert max(marginals) <= any_probability <= round(sum(marginals), 2)


def main() -> None:
    rows: list[dict[str, str]] = []
    for country, values in CURVES.items():
        for event in ("imported_case", "local_transmission"):
            for index, (horizon, horizon_date, days) in enumerate(HORIZONS):
                rows.append({
                    "forecast_date": FORECAST_DATE,
                    "anchor_date": ANCHOR_DATE,
                    "days_from_anchor": str(days),
                    "source_countries": SOURCE_COUNTRIES,
                    "neighbour_country": country,
                    "event": event,
                    "horizon": horizon,
                    "horizon_date": horizon_date,
                    "probability": f"{values[event][index]:.2f}",
                })
    for event in ("imported_case", "local_transmission"):
        for index, (horizon, horizon_date, days) in enumerate(HORIZONS):
            rows.append({
                "forecast_date": FORECAST_DATE,
                "anchor_date": ANCHOR_DATE,
                "days_from_anchor": str(days),
                "source_countries": SOURCE_COUNTRIES,
                "neighbour_country": "ANY_NEIGHBOUR",
                "event": event,
                "horizon": horizon,
                "horizon_date": horizon_date,
                "probability": f"{aggregate(event, index):.2f}",
            })
    validate(rows)
    output = Path("forecasts/spread/2026-09-01_full.csv")
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    main()
