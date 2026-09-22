#!/usr/bin/env python3
"""Generate and validate the 2026-09-22 BDBV neighbour spillover forecast."""

from __future__ import annotations

import csv
import math
from datetime import date, timedelta
from pathlib import Path


FORECAST_DATE = date(2026, 9, 22)
ANCHOR_DATE = date(2026, 9, 19)
SOURCE_COUNTRIES = "DRC;Uganda"
NEIGHBOURS = [
    "Republic of the Congo",
    "Central African Republic",
    "South Sudan",
    "Rwanda",
    "Burundi",
    "Tanzania",
    "Zambia",
    "Angola",
    "Kenya",
]
HORIZONS = [1, 2, 3, 4]
HORIZON_DATES = [date(2026, 9, 27), date(2026, 10, 4), date(2026, 10, 11), date(2026, 10, 18)]

# Elicited cumulative probabilities, informed by the repository evidence described
# in the accompanying reasoning note. Values are intentionally kept to two decimals
# so the CSV is directly auditable. They are not fitted model outputs.
PROBABILITIES = {
    "South Sudan": {
        "imported_case": [0.17, 0.33, 0.47, 0.58],
        "local_transmission": [0.05, 0.10, 0.17, 0.24],
    },
    "Rwanda": {
        "imported_case": [0.12, 0.23, 0.33, 0.42],
        "local_transmission": [0.03, 0.08, 0.13, 0.19],
    },
    "Tanzania": {
        "imported_case": [0.08, 0.16, 0.23, 0.31],
        "local_transmission": [0.02, 0.05, 0.09, 0.13],
    },
    "Burundi": {
        "imported_case": [0.06, 0.13, 0.19, 0.25],
        "local_transmission": [0.02, 0.04, 0.07, 0.11],
    },
    "Central African Republic": {
        "imported_case": [0.07, 0.14, 0.21, 0.28],
        "local_transmission": [0.02, 0.05, 0.09, 0.12],
    },
    "Kenya": {
        "imported_case": [0.05, 0.10, 0.15, 0.19],
        "local_transmission": [0.01, 0.03, 0.05, 0.08],
    },
    "Zambia": {
        "imported_case": [0.02, 0.05, 0.08, 0.11],
        "local_transmission": [0.01, 0.02, 0.04, 0.06],
    },
    "Republic of the Congo": {
        "imported_case": [0.01, 0.02, 0.04, 0.06],
        "local_transmission": [0.01, 0.02, 0.03, 0.04],
    },
    "Angola": {
        "imported_case": [0.01, 0.02, 0.04, 0.06],
        "local_transmission": [0.01, 0.02, 0.03, 0.04],
    },
}

HEADER = [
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


def aggregate(values: list[float]) -> float:
    """Approximate-independence P(at least one country observes the event)."""
    return 1.0 - math.prod(1.0 - value for value in values)


def output_path() -> Path:
    directory = Path("forecasts/spread")
    base = directory / f"{FORECAST_DATE.isoformat()}_full.csv"
    if not base.exists():
        return base
    version = 2
    while (directory / f"{FORECAST_DATE.isoformat()}_full_v{version}.csv").exists():
        version += 1
    return directory / f"{FORECAST_DATE.isoformat()}_full_v{version}.csv"


def build_rows() -> list[dict[str, str]]:
    rows: list[dict[str, str]] = []
    anchor_days = (FORECAST_DATE - ANCHOR_DATE).days
    for neighbour in NEIGHBOURS:
        for event in ("imported_case", "local_transmission"):
            for horizon, horizon_date in zip(HORIZONS, HORIZON_DATES):
                value = PROBABILITIES[neighbour][event][horizon - 1]
                rows.append(
                    {
                        "forecast_date": FORECAST_DATE.isoformat(),
                        "anchor_date": ANCHOR_DATE.isoformat(),
                        "days_from_anchor": str((horizon_date - ANCHOR_DATE).days),
                        "source_countries": SOURCE_COUNTRIES,
                        "neighbour_country": neighbour,
                        "event": event,
                        "horizon": f"+{horizon}",
                        "horizon_date": horizon_date.isoformat(),
                        "probability": f"{value:.2f}",
                    }
                )

    # Aggregate from the same two-decimal country probabilities written above.
    for event in ("imported_case", "local_transmission"):
        for horizon, horizon_date in zip(HORIZONS, HORIZON_DATES):
            country_values = [PROBABILITIES[n][event][horizon - 1] for n in NEIGHBOURS]
            value = round(aggregate(country_values) + 1e-12, 2)
            rows.append(
                {
                    "forecast_date": FORECAST_DATE.isoformat(),
                    "anchor_date": ANCHOR_DATE.isoformat(),
                    "days_from_anchor": str((horizon_date - ANCHOR_DATE).days),
                    "source_countries": SOURCE_COUNTRIES,
                    "neighbour_country": "ANY_NEIGHBOUR",
                    "event": event,
                    "horizon": f"+{horizon}",
                    "horizon_date": horizon_date.isoformat(),
                    "probability": f"{value:.2f}",
                }
            )
    return rows


def validate(rows: list[dict[str, str]]) -> None:
    assert len(rows) == 9 * 2 * 4 + 2 * 4
    assert all(list(row) == HEADER for row in rows)
    assert all(0.0 <= float(row["probability"]) <= 1.0 for row in rows)
    assert all(len(row["probability"].split(".")) == 2 for row in rows)
    assert all(row["source_countries"] == SOURCE_COUNTRIES for row in rows)
    assert all(row["neighbour_country"] not in {"DRC", "Uganda"} for row in rows)
    assert all((date.fromisoformat(row["horizon_date"]) - ANCHOR_DATE).days == int(row["days_from_anchor"]) for row in rows)

    by_key: dict[tuple[str, str], list[float]] = {}
    for row in rows:
        if row["neighbour_country"] != "ANY_NEIGHBOUR":
            by_key.setdefault((row["neighbour_country"], row["event"]), []).append(float(row["probability"]))
    for (neighbour, event), values in by_key.items():
        assert values == sorted(values), (neighbour, event, values)
    for neighbour in NEIGHBOURS:
        imported = by_key[(neighbour, "imported_case")]
        local = by_key[(neighbour, "local_transmission")]
        assert all(l <= i for l, i in zip(local, imported)), (neighbour, imported, local)

    for event in ("imported_case", "local_transmission"):
        for index, horizon in enumerate(HORIZONS):
            country_values = [float(rows_for(rows, n, event, horizon)["probability"]) for n in NEIGHBOURS]
            any_value = float(rows_for(rows, "ANY_NEIGHBOUR", event, horizon)["probability"])
            assert max(country_values) <= any_value <= sum(country_values), (event, horizon, country_values, any_value)


def rows_for(rows: list[dict[str, str]], neighbour: str, event: str, horizon: int) -> dict[str, str]:
    target = f"+{horizon}"
    matches = [row for row in rows if row["neighbour_country"] == neighbour and row["event"] == event and row["horizon"] == target]
    assert len(matches) == 1
    return matches[0]


def main() -> None:
    rows = build_rows()
    validate(rows)
    path = output_path()
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=HEADER)
        writer.writeheader()
        writer.writerows(rows)
    print(path)
    for event in ("imported_case", "local_transmission"):
        values = [rows_for(rows, "ANY_NEIGHBOUR", event, horizon)["probability"] for horizon in HORIZONS]
        print(f"{event}: {', '.join(values)}")


if __name__ == "__main__":
    main()
