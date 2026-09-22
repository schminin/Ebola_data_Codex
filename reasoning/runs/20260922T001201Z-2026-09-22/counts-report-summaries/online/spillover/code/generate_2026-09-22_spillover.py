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

# Cumulative probabilities by week +1..+4. Country-specific mobility,
# preparedness and reporting adjustments are expert structural priors, as
# documented in the accompanying reasoning note.
IMPORTED = {
    "South Sudan": [0.10, 0.18, 0.25, 0.32],
    "Rwanda": [0.05, 0.09, 0.14, 0.18],
    "Burundi": [0.04, 0.08, 0.12, 0.15],
    "Central African Republic": [0.05, 0.09, 0.14, 0.18],
    "Tanzania": [0.03, 0.06, 0.09, 0.12],
    "Republic of the Congo": [0.04, 0.07, 0.10, 0.13],
    "Kenya": [0.02, 0.04, 0.06, 0.08],
    "Zambia": [0.02, 0.04, 0.06, 0.08],
    "Angola": [0.01, 0.02, 0.04, 0.05],
}
LOCAL = {
    "South Sudan": [0.03, 0.06, 0.10, 0.15],
    "Rwanda": [0.02, 0.04, 0.07, 0.09],
    "Burundi": [0.01, 0.03, 0.05, 0.07],
    "Central African Republic": [0.02, 0.04, 0.07, 0.09],
    "Tanzania": [0.01, 0.02, 0.04, 0.05],
    "Republic of the Congo": [0.01, 0.02, 0.04, 0.05],
    "Kenya": [0.01, 0.02, 0.03, 0.04],
    "Zambia": [0.01, 0.01, 0.02, 0.03],
    "Angola": [0.01, 0.01, 0.02, 0.02],
}


def next_sunday(day: date) -> date:
    return day + timedelta(days=(6 - day.weekday()) % 7)


def aggregate(values: list[float]) -> float:
    return 1.0 - math.prod(1.0 - value for value in values)


def validate(rows: list[dict[str, str]]) -> None:
    expected_header = [
        "forecast_date", "anchor_date", "days_from_anchor", "source_countries",
        "neighbour_country", "event", "horizon", "horizon_date", "probability",
    ]
    assert list(rows[0]) == expected_header
    assert len(rows) == 80
    assert sum(row["neighbour_country"] == "ANY_NEIGHBOUR" for row in rows) == 8
    assert set(row["neighbour_country"] for row in rows) == set(NEIGHBOURS) | {"ANY_NEIGHBOUR"}
    for row in rows:
        p = float(row["probability"])
        assert 0.0 <= p <= 1.0
        assert row["source_countries"] == SOURCE_COUNTRIES
        assert row["forecast_date"] == FORECAST_DATE.isoformat()
        assert row["anchor_date"] == ANCHOR_DATE.isoformat()
    for country in list(NEIGHBOURS) + ["ANY_NEIGHBOUR"]:
        for event in ("imported_case", "local_transmission"):
            curve = [
                float(row["probability"])
                for row in rows
                if row["neighbour_country"] == country and row["event"] == event
            ]
            assert len(curve) == 4 and curve == sorted(curve)
        for i in range(4):
            imported = next(float(row["probability"]) for row in rows
                            if row["neighbour_country"] == country
                            and row["event"] == "imported_case"
                            and row["horizon"] == f"+{i + 1}")
            local = next(float(row["probability"]) for row in rows
                         if row["neighbour_country"] == country
                         and row["event"] == "local_transmission"
                         and row["horizon"] == f"+{i + 1}")
            assert local <= imported
    for event, source in (("imported_case", IMPORTED), ("local_transmission", LOCAL)):
        for i in range(4):
            country_values = [source[country][i] for country in NEIGHBOURS]
            any_value = aggregate(country_values)
            row_value = next(float(row["probability"]) for row in rows
                             if row["neighbour_country"] == "ANY_NEIGHBOUR"
                             and row["event"] == event and row["horizon"] == f"+{i + 1}")
            assert abs(row_value - round(any_value, 2)) < 1e-9
            assert max(country_values) <= row_value + 1e-9
            assert row_value <= sum(country_values) + 1e-9


def main() -> None:
    first_week = next_sunday(FORECAST_DATE)
    horizons = [first_week + timedelta(days=7 * i) for i in range(4)]
    rows: list[dict[str, str]] = []

    def add(country: str, event: str, values: list[float]) -> None:
        for i, (horizon_date, probability) in enumerate(zip(horizons, values), 1):
            rows.append({
                "forecast_date": FORECAST_DATE.isoformat(),
                "anchor_date": ANCHOR_DATE.isoformat(),
                "days_from_anchor": str((horizon_date - ANCHOR_DATE).days),
                "source_countries": SOURCE_COUNTRIES,
                "neighbour_country": country,
                "event": event,
                "horizon": f"+{i}",
                "horizon_date": horizon_date.isoformat(),
                "probability": f"{probability:.2f}",
            })

    for country in NEIGHBOURS:
        add(country, "imported_case", IMPORTED[country])
        add(country, "local_transmission", LOCAL[country])
    add("ANY_NEIGHBOUR", "imported_case", [round(aggregate([IMPORTED[c][i] for c in NEIGHBOURS]), 2) for i in range(4)])
    add("ANY_NEIGHBOUR", "local_transmission", [round(aggregate([LOCAL[c][i] for c in NEIGHBOURS]), 2) for i in range(4)])

    output_dir = Path("forecasts/spread")
    output_dir.mkdir(parents=True, exist_ok=True)
    output = output_dir / f"{FORECAST_DATE.isoformat()}_full.csv"
    if output.exists():
        version = 2
        while (output_dir / f"{FORECAST_DATE.isoformat()}_full_v{version}.csv").exists():
            version += 1
        output = output_dir / f"{FORECAST_DATE.isoformat()}_full_v{version}.csv"
    with output.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    validate(rows)
    print(output)
    print("ANY imported", [round(aggregate([IMPORTED[c][i] for c in NEIGHBOURS]), 2) for i in range(4)])
    print("ANY local", [round(aggregate([LOCAL[c][i] for c in NEIGHBOURS]), 2) for i in range(4)])
    print("validated", len(rows), "rows")


if __name__ == "__main__":
    main()
