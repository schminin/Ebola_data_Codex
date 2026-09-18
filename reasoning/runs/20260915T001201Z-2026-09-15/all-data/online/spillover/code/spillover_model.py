#!/usr/bin/env python3
"""Generate the 2026-09-15 BDBV neighbour spillover forecast.

This is a deterministic elicitation record, not a fitted transmission model.
Country probabilities are entered as cumulative weekly probabilities; aggregate
rows use the requested approximate-independence complement formula.
"""

from __future__ import annotations

import csv
import math
from datetime import date, timedelta
from pathlib import Path


FORECAST_DATE = date(2026, 9, 15)
ANCHOR_DATE = date(2026, 9, 12)
SOURCE_COUNTRIES = "DRC;Uganda"
HORIZON_DATES = [date(2026, 9, 20), date(2026, 9, 27), date(2026, 10, 4), date(2026, 10, 11)]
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

# Cumulative probabilities at horizons +1..+4. These are elicited from the
# repository evidence described in reasoning/2026-09-15_spread-forecast-full.md.
PROBABILITIES = {
    "South Sudan": {
        "imported_case": [0.16, 0.31, 0.44, 0.55],
        "local_transmission": [0.04, 0.09, 0.16, 0.23],
    },
    "Rwanda": {
        "imported_case": [0.11, 0.21, 0.30, 0.39],
        "local_transmission": [0.03, 0.07, 0.12, 0.18],
    },
    "Tanzania": {
        "imported_case": [0.08, 0.15, 0.22, 0.30],
        "local_transmission": [0.02, 0.05, 0.08, 0.12],
    },
    "Burundi": {
        "imported_case": [0.06, 0.12, 0.18, 0.24],
        "local_transmission": [0.02, 0.04, 0.07, 0.10],
    },
    "Central African Republic": {
        "imported_case": [0.05, 0.11, 0.17, 0.23],
        "local_transmission": [0.01, 0.04, 0.07, 0.10],
    },
    "Kenya": {
        "imported_case": [0.05, 0.09, 0.14, 0.18],
        "local_transmission": [0.01, 0.03, 0.05, 0.08],
    },
    "Zambia": {
        "imported_case": [0.02, 0.05, 0.08, 0.10],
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


def aggregate(event: str, horizon_index: int) -> float:
    values = [PROBABILITIES[n][event][horizon_index] for n in NEIGHBOURS]
    return 1.0 - math.prod(1.0 - value for value in values)


def build_rows() -> list[dict[str, str]]:
    rows: list[dict[str, str]] = []
    header = [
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
    for neighbour in NEIGHBOURS + ["ANY_NEIGHBOUR"]:
        for event in ("imported_case", "local_transmission"):
            for i, horizon_date in enumerate(HORIZON_DATES):
                probability = (
                    aggregate(event, i)
                    if neighbour == "ANY_NEIGHBOUR"
                    else PROBABILITIES[neighbour][event][i]
                )
                rows.append(
                    {
                        "forecast_date": FORECAST_DATE.isoformat(),
                        "anchor_date": ANCHOR_DATE.isoformat(),
                        "days_from_anchor": str((horizon_date - ANCHOR_DATE).days),
                        "source_countries": SOURCE_COUNTRIES,
                        "neighbour_country": neighbour,
                        "event": event,
                        "horizon": f"+{i + 1}",
                        "horizon_date": horizon_date.isoformat(),
                        "probability": f"{probability:.2f}",
                    }
                )
    return header, rows


def validate(header: list[str], rows: list[dict[str, str]]) -> None:
    expected_header = [
        "forecast_date", "anchor_date", "days_from_anchor", "source_countries",
        "neighbour_country", "event", "horizon", "horizon_date", "probability",
    ]
    assert header == expected_header
    assert len(rows) == 80
    assert {row["neighbour_country"] for row in rows} == set(NEIGHBOURS) | {"ANY_NEIGHBOUR"}
    for row in rows:
        probability = float(row["probability"])
        assert 0.0 <= probability <= 1.0
        assert len(row["probability"].split(".")[1]) == 2
    for neighbour in NEIGHBOURS + ["ANY_NEIGHBOUR"]:
        for event in ("imported_case", "local_transmission"):
            values = [
                float(row["probability"])
                for row in rows
                if row["neighbour_country"] == neighbour and row["event"] == event
            ]
            assert values == sorted(values)
        imported = [
            float(row["probability"])
            for row in rows
            if row["neighbour_country"] == neighbour and row["event"] == "imported_case"
        ]
        local = [
            float(row["probability"])
            for row in rows
            if row["neighbour_country"] == neighbour and row["event"] == "local_transmission"
        ]
        assert all(l <= i for l, i in zip(local, imported))
    for event in ("imported_case", "local_transmission"):
        for i in range(4):
            countries = [PROBABILITIES[n][event][i] for n in NEIGHBOURS]
            any_value = float(
                next(
                    row["probability"]
                    for row in rows
                    if row["neighbour_country"] == "ANY_NEIGHBOUR"
                    and row["event"] == event
                    and row["horizon"] == f"+{i + 1}"
                )
            )
            assert max(countries) <= any_value + 0.005
            assert any_value <= sum(countries) + 0.005


def main() -> None:
    output = Path("forecasts/spread/2026-09-15_full.csv")
    header, rows = build_rows()
    validate(header, rows)
    with output.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=header)
        writer.writeheader()
        writer.writerows(rows)
    for event in ("imported_case", "local_transmission"):
        print(event, [f"{aggregate(event, i):.6f}" for i in range(4)])
    print(f"wrote {output} ({len(rows)} data rows)")


if __name__ == "__main__":
    main()
