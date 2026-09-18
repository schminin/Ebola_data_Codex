"""Generate and validate the 2026-08-18 BDBV neighbour-spillover forecast."""
from __future__ import annotations

import csv
import math
from datetime import date, timedelta
from pathlib import Path

ROOT = Path("/work")
FORECAST_DATE = date(2026, 8, 18)
ANCHOR_DATE = date(2026, 8, 11)
SOURCES = "DRC;Uganda"
NEIGHBOURS = [
    "Republic of the Congo", "Central African Republic", "South Sudan",
    "Rwanda", "Burundi", "Tanzania", "Zambia", "Angola", "Kenya",
]

# Cumulative, elicited probabilities at the four Sunday horizons.  Country
# differences reflect the evidence/structural priors documented in the paired
# reasoning note; values are deliberately not derived from target-country counts.
P = {
    "Republic of the Congo": {"imported_case": [0.10, 0.17, 0.24, 0.30], "local_transmission": [0.04, 0.07, 0.11, 0.14]},
    "Central African Republic": {"imported_case": [0.04, 0.07, 0.11, 0.15], "local_transmission": [0.01, 0.02, 0.04, 0.05]},
    "South Sudan": {"imported_case": [0.09, 0.15, 0.22, 0.27], "local_transmission": [0.03, 0.05, 0.08, 0.12]},
    "Rwanda": {"imported_case": [0.08, 0.15, 0.21, 0.25], "local_transmission": [0.03, 0.05, 0.08, 0.11]},
    "Burundi": {"imported_case": [0.06, 0.11, 0.16, 0.20], "local_transmission": [0.02, 0.04, 0.06, 0.08]},
    "Tanzania": {"imported_case": [0.07, 0.13, 0.19, 0.23], "local_transmission": [0.02, 0.05, 0.07, 0.10]},
    "Zambia": {"imported_case": [0.04, 0.08, 0.12, 0.16], "local_transmission": [0.01, 0.03, 0.04, 0.05]},
    "Angola": {"imported_case": [0.02, 0.05, 0.07, 0.10], "local_transmission": [0.01, 0.02, 0.02, 0.03]},
    "Kenya": {"imported_case": [0.03, 0.06, 0.09, 0.12], "local_transmission": [0.01, 0.02, 0.03, 0.04]},
}


def first_sunday_on_or_after(day: date) -> date:
    return day + timedelta(days=(6 - day.weekday()) % 7)


def output_path() -> Path:
    directory = ROOT / "forecasts" / "spread"
    directory.mkdir(parents=True, exist_ok=True)
    base = directory / f"{FORECAST_DATE.isoformat()}_full.csv"
    if not base.exists():
        return base
    version = 2
    while True:
        candidate = directory / f"{FORECAST_DATE.isoformat()}_full_v{version}.csv"
        if not candidate.exists():
            return candidate
        version += 1


def main() -> None:
    horizon1 = first_sunday_on_or_after(FORECAST_DATE)
    horizons = [horizon1 + timedelta(days=7 * i) for i in range(4)]
    assert horizons == [date(2026, 8, 23), date(2026, 8, 30), date(2026, 9, 6), date(2026, 9, 13)]

    rows = []
    for country in NEIGHBOURS:
        for event in ("imported_case", "local_transmission"):
            for i, (horizon_date, probability) in enumerate(zip(horizons, P[country][event]), 1):
                rows.append({
                    "forecast_date": FORECAST_DATE.isoformat(),
                    "anchor_date": ANCHOR_DATE.isoformat(),
                    "days_from_anchor": (horizon_date - ANCHOR_DATE).days,
                    "source_countries": SOURCES,
                    "neighbour_country": country,
                    "event": event,
                    "horizon": f"+{i}",
                    "horizon_date": horizon_date.isoformat(),
                    "probability": f"{probability:.2f}",
                })

    for event in ("imported_case", "local_transmission"):
        for i, horizon_date in enumerate(horizons, 1):
            individual = [P[country][event][i - 1] for country in NEIGHBOURS]
            probability = round(1 - math.prod(1 - value for value in individual), 2)
            rows.append({
                "forecast_date": FORECAST_DATE.isoformat(),
                "anchor_date": ANCHOR_DATE.isoformat(),
                "days_from_anchor": (horizon_date - ANCHOR_DATE).days,
                "source_countries": SOURCES,
                "neighbour_country": "ANY_NEIGHBOUR",
                "event": event,
                "horizon": f"+{i}",
                "horizon_date": horizon_date.isoformat(),
                "probability": f"{probability:.2f}",
            })

    # Validate requested coherence conditions on values as written to CSV.
    assert len(rows) == 80
    assert all(0 <= float(row["probability"]) <= 1 for row in rows)
    for country in NEIGHBOURS:
        for event in ("imported_case", "local_transmission"):
            values = P[country][event]
            assert values == sorted(values)
        assert all(a <= b for a, b in zip(P[country]["local_transmission"], P[country]["imported_case"]))
    for event in ("imported_case", "local_transmission"):
        any_values = [float(row["probability"]) for row in rows if row["neighbour_country"] == "ANY_NEIGHBOUR" and row["event"] == event]
        assert any_values == sorted(any_values)
        for i, aggregate in enumerate(any_values):
            values = [P[country][event][i] for country in NEIGHBOURS]
            assert max(values) <= aggregate <= round(sum(values), 2)

    fieldnames = ["forecast_date", "anchor_date", "days_from_anchor", "source_countries", "neighbour_country", "event", "horizon", "horizon_date", "probability"]
    path = output_path()
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)
    print(path)


if __name__ == "__main__":
    main()
