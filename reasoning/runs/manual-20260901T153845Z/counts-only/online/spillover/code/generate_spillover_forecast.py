from __future__ import annotations

import csv
import math
from datetime import date, timedelta
from pathlib import Path


FORECAST_DATE = date(2026, 9, 1)
ANCHOR_DATE = date(2026, 8, 30)
SOURCE_COUNTRIES = "DRC;Uganda"

# These are cumulative probabilities of an officially observed event.  The
# country-specific values are expert-calibrated hazard priors informed by the
# repository series and the high-level WHO risk assessments documented in the
# companion reasoning note.  Values are kept at two decimals as required by
# the output contract.
NEIGHBOURS = {
    "Republic of the Congo": {
        "imported_case": [0.11, 0.19, 0.27, 0.35],
        "local_transmission": [0.03, 0.06, 0.10, 0.14],
    },
    "Central African Republic": {
        "imported_case": [0.15, 0.24, 0.33, 0.41],
        "local_transmission": [0.04, 0.08, 0.12, 0.16],
    },
    "South Sudan": {
        "imported_case": [0.18, 0.28, 0.38, 0.47],
        "local_transmission": [0.06, 0.10, 0.15, 0.20],
    },
    "Rwanda": {
        "imported_case": [0.13, 0.22, 0.31, 0.39],
        "local_transmission": [0.04, 0.08, 0.12, 0.16],
    },
    "Burundi": {
        "imported_case": [0.09, 0.16, 0.23, 0.30],
        "local_transmission": [0.03, 0.06, 0.09, 0.12],
    },
    "Tanzania": {
        "imported_case": [0.10, 0.17, 0.25, 0.32],
        "local_transmission": [0.03, 0.06, 0.09, 0.13],
    },
    "Zambia": {
        "imported_case": [0.06, 0.11, 0.16, 0.21],
        "local_transmission": [0.02, 0.04, 0.06, 0.08],
    },
    "Angola": {
        "imported_case": [0.04, 0.08, 0.12, 0.16],
        "local_transmission": [0.01, 0.02, 0.04, 0.06],
    },
    "Kenya": {
        "imported_case": [0.08, 0.14, 0.20, 0.27],
        "local_transmission": [0.02, 0.04, 0.07, 0.10],
    },
}

EVENTS = ("imported_case", "local_transmission")
HORIZONS = ("+1", "+2", "+3", "+4")


def next_sundays(start: date, n: int) -> list[date]:
    days_until_sunday = (6 - start.weekday()) % 7
    first = start + timedelta(days=days_until_sunday or 7)
    return [first + timedelta(days=7 * i) for i in range(n)]


def output_path(directory: Path, stem: str) -> Path:
    candidate = directory / f"{stem}.csv"
    if not candidate.exists():
        return candidate
    version = 2
    while True:
        candidate = directory / f"{stem}_v{version}.csv"
        if not candidate.exists():
            return candidate
        version += 1


def main() -> None:
    horizon_dates = next_sundays(FORECAST_DATE, 4)
    probabilities = {
        country: {event: [float(x) for x in values[event]] for event in EVENTS}
        for country, values in NEIGHBOURS.items()
    }

    rows = []
    for country, events in probabilities.items():
        for event in EVENTS:
            for idx, horizon in enumerate(HORIZONS):
                rows.append(
                    {
                        "forecast_date": FORECAST_DATE.isoformat(),
                        "anchor_date": ANCHOR_DATE.isoformat(),
                        "days_from_anchor": str((horizon_dates[idx] - ANCHOR_DATE).days),
                        "source_countries": SOURCE_COUNTRIES,
                        "neighbour_country": country,
                        "event": event,
                        "horizon": horizon,
                        "horizon_date": horizon_dates[idx].isoformat(),
                        "probability": f"{events[event][idx]:.2f}",
                    }
                )

    for event in EVENTS:
        for idx, horizon in enumerate(HORIZONS):
            aggregate = 1.0
            for country in probabilities:
                aggregate *= 1.0 - probabilities[country][event][idx]
            aggregate = 1.0 - aggregate
            rows.append(
                {
                    "forecast_date": FORECAST_DATE.isoformat(),
                    "anchor_date": ANCHOR_DATE.isoformat(),
                    "days_from_anchor": str((horizon_dates[idx] - ANCHOR_DATE).days),
                    "source_countries": SOURCE_COUNTRIES,
                    "neighbour_country": "ANY_NEIGHBOUR",
                    "event": event,
                    "horizon": horizon,
                    "horizon_date": horizon_dates[idx].isoformat(),
                    "probability": f"{aggregate:.2f}",
                }
            )

    out_dir = Path("forecasts/spread")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = output_path(out_dir, FORECAST_DATE.isoformat() + "_full")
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
    with out_path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    print(out_path)
    for event in EVENTS:
        values = []
        for idx in range(4):
            aggregate = 1.0
            for country in probabilities:
                aggregate *= 1.0 - probabilities[country][event][idx]
            aggregate = 1.0 - aggregate
            values.append(f"{aggregate:.6f}")
        print(event, values)


if __name__ == "__main__":
    main()
