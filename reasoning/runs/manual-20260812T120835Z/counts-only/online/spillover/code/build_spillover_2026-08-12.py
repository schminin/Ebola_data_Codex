from __future__ import annotations

import csv
from datetime import date, timedelta
from math import prod
from pathlib import Path


FORECAST_DATE = date(2026, 8, 12)
ANCHOR_DATE = date(2026, 8, 10)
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
HORIZONS = [
    ("+1", date(2026, 8, 16)),
    ("+2", date(2026, 8, 23)),
    ("+3", date(2026, 8, 30)),
    ("+4", date(2026, 9, 6)),
]

# Transparent structured elicitation. Values are cumulative and unrounded here.
COUNTRY_PROBABILITIES = {
    "imported_case": {
        "Republic of the Congo": [0.08, 0.14, 0.20, 0.26],
        "Central African Republic": [0.03, 0.06, 0.09, 0.12],
        "South Sudan": [0.07, 0.13, 0.18, 0.23],
        "Rwanda": [0.07, 0.13, 0.18, 0.22],
        "Burundi": [0.05, 0.09, 0.13, 0.17],
        "Tanzania": [0.06, 0.12, 0.17, 0.20],
        "Zambia": [0.03, 0.07, 0.10, 0.13],
        "Angola": [0.02, 0.04, 0.06, 0.08],
        "Kenya": [0.02, 0.05, 0.08, 0.10],
    },
    "local_transmission": {
        "Republic of the Congo": [0.03, 0.06, 0.09, 0.12],
        "Central African Republic": [0.01, 0.02, 0.03, 0.04],
        "South Sudan": [0.02, 0.04, 0.07, 0.10],
        "Rwanda": [0.02, 0.04, 0.07, 0.09],
        "Burundi": [0.02, 0.04, 0.06, 0.07],
        "Tanzania": [0.02, 0.04, 0.06, 0.08],
        "Zambia": [0.01, 0.02, 0.03, 0.04],
        "Angola": [0.01, 0.01, 0.02, 0.03],
        "Kenya": [0.01, 0.02, 0.03, 0.03],
    },
}


def output_path() -> Path:
    base = Path("forecasts/spread") / f"{FORECAST_DATE.isoformat()}_full.csv"
    if not base.exists():
        return base
    version = 2
    while True:
        candidate = base.with_name(f"{FORECAST_DATE.isoformat()}_full_v{version}.csv")
        if not candidate.exists():
            return candidate
        version += 1


def validate_input_anchor() -> None:
    with Path("data/processed/DRC_numerical_data_daily.csv").open(newline="") as fh:
        rows = list(csv.DictReader(fh))
    assert rows[-1]["date"] == ANCHOR_DATE.isoformat()
    assert rows[-1]["national_cumulative_confirmed_cases"] == "4449"
    assert rows[-1]["national_cumulative_confirmed_deaths"] == "2061"

    with Path("data/processed/uganda/numerical_data_uganda_numerical_values.csv").open(newline="") as fh:
        rows = list(csv.DictReader(fh))
    assert rows[-1]["date"] == "2026-07-28"
    assert rows[-1]["cumulative_confirmed_cases"] == "20"


def build_rows() -> list[dict[str, str]]:
    rows: list[dict[str, str]] = []
    for neighbour in NEIGHBOURS:
        for event in ("imported_case", "local_transmission"):
            for idx, (horizon, horizon_date) in enumerate(HORIZONS):
                probability = COUNTRY_PROBABILITIES[event][neighbour][idx]
                rows.append(
                    {
                        "forecast_date": FORECAST_DATE.isoformat(),
                        "anchor_date": ANCHOR_DATE.isoformat(),
                        "days_from_anchor": str((horizon_date - ANCHOR_DATE).days),
                        "source_countries": SOURCE_COUNTRIES,
                        "neighbour_country": neighbour,
                        "event": event,
                        "horizon": horizon,
                        "horizon_date": horizon_date.isoformat(),
                        "probability": f"{probability:.2f}",
                    }
                )

    for event in ("imported_case", "local_transmission"):
        for idx, (horizon, horizon_date) in enumerate(HORIZONS):
            ps = [COUNTRY_PROBABILITIES[event][n][idx] for n in NEIGHBOURS]
            aggregate = 1.0 - prod(1.0 - p for p in ps)
            rows.append(
                {
                    "forecast_date": FORECAST_DATE.isoformat(),
                    "anchor_date": ANCHOR_DATE.isoformat(),
                    "days_from_anchor": str((horizon_date - ANCHOR_DATE).days),
                    "source_countries": SOURCE_COUNTRIES,
                    "neighbour_country": "ANY_NEIGHBOUR",
                    "event": event,
                    "horizon": horizon,
                    "horizon_date": horizon_date.isoformat(),
                    "probability": f"{aggregate:.2f}",
                }
            )
    return rows


def validate_rows(rows: list[dict[str, str]]) -> None:
    assert len(rows) == 80
    assert all(0.0 <= float(r["probability"]) <= 1.0 for r in rows)
    assert {r["neighbour_country"] for r in rows} == set(NEIGHBOURS) | {"ANY_NEIGHBOUR"}
    assert {r["event"] for r in rows} == {"imported_case", "local_transmission"}
    assert {r["horizon"] for r in rows} == {"+1", "+2", "+3", "+4"}

    for neighbour in NEIGHBOURS:
        for event in ("imported_case", "local_transmission"):
            ps = [
                float(r["probability"])
                for r in rows
                if r["neighbour_country"] == neighbour and r["event"] == event
            ]
            assert ps == sorted(ps)
        imported = {
            r["horizon"]: float(r["probability"])
            for r in rows
            if r["neighbour_country"] == neighbour and r["event"] == "imported_case"
        }
        local = {
            r["horizon"]: float(r["probability"])
            for r in rows
            if r["neighbour_country"] == neighbour and r["event"] == "local_transmission"
        }
        assert all(local[h] <= imported[h] for h in imported)

    for event in ("imported_case", "local_transmission"):
        for horizon, _ in HORIZONS:
            ps = [
                float(r["probability"])
                for r in rows
                if r["neighbour_country"] in NEIGHBOURS
                and r["event"] == event
                and r["horizon"] == horizon
            ]
            aggregate = next(
                float(r["probability"])
                for r in rows
                if r["neighbour_country"] == "ANY_NEIGHBOUR"
                and r["event"] == event
                and r["horizon"] == horizon
            )
            assert max(ps) <= aggregate <= sum(ps)


def main() -> None:
    validate_input_anchor()
    rows = build_rows()
    validate_rows(rows)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = [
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
    with path.open("w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)
    print(path)
    for event in ("imported_case", "local_transmission"):
        values = [
            next(
                r["probability"]
                for r in rows
                if r["neighbour_country"] == "ANY_NEIGHBOUR"
                and r["event"] == event
                and r["horizon"] == horizon
            )
            for horizon, _ in HORIZONS
        ]
        print(event, values)


if __name__ == "__main__":
    main()
