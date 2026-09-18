#!/usr/bin/env python3
"""Build and validate the 2026-08-03 four-week BDBV neighbour forecast.

Endpoints are documented structural-prior/evidence calibrations in the companion
reasoning note.  The conversion to horizons uses a constant Poisson hazard:
P(T <= d) = 1 - exp(-lambda*d), lambda = -log(1-p29)/29.
"""

from __future__ import annotations

import csv
import math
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

# Four-week cumulative endpoint probabilities.  Values are calibration inputs,
# not observed rates: see reasoning/2026-08-03_spread-forecast-full.md.
P29 = {
    "Republic of the Congo": {"imported_case": 0.05, "local_transmission": 0.02},
    "Central African Republic": {"imported_case": 0.13, "local_transmission": 0.05},
    "South Sudan": {"imported_case": 0.24, "local_transmission": 0.10},
    "Rwanda": {"imported_case": 0.21, "local_transmission": 0.09},
    "Burundi": {"imported_case": 0.13, "local_transmission": 0.05},
    "Tanzania": {"imported_case": 0.14, "local_transmission": 0.05},
    "Zambia": {"imported_case": 0.08, "local_transmission": 0.03},
    "Angola": {"imported_case": 0.05, "local_transmission": 0.02},
    "Kenya": {"imported_case": 0.04, "local_transmission": 0.02},
}

HEADER = [
    "forecast_date", "anchor_date", "days_from_anchor", "source_countries",
    "neighbour_country", "event", "horizon", "horizon_date", "probability",
]


def cumulative_probability(p29: float, days: int) -> float:
    hazard = -math.log1p(-p29) / 29
    return 1 - math.exp(-hazard * days)


def build_rows() -> list[dict[str, str]]:
    rows: list[dict[str, str]] = []
    unrounded: dict[tuple[str, str, str], float] = {}
    for country, endpoints in P29.items():
        for event, endpoint in endpoints.items():
            for horizon, horizon_date in HORIZONS:
                days = (horizon_date - ANCHOR_DATE).days
                probability = cumulative_probability(endpoint, days)
                unrounded[(country, event, horizon)] = probability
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
            probability = 1 - math.prod(
                1 - unrounded[(country, event, horizon)] for country in P29
            )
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
    return rows


def validate(rows: list[dict[str, str]]) -> None:
    assert len(rows) == 80
    assert list(rows[0]) == HEADER
    groups: dict[tuple[str, str], list[dict[str, str]]] = {}
    for row in rows:
        assert set(row) == set(HEADER)
        assert 0 <= float(row["probability"]) <= 1
        groups.setdefault((row["neighbour_country"], row["event"]), []).append(row)
    assert len(groups) == 20
    for key, group in groups.items():
        group.sort(key=lambda r: r["horizon"])
        assert len(group) == 4, key
        values = [float(row["probability"]) for row in group]
        assert values == sorted(values), (key, values)
    for country in P29:
        for horizon, _ in HORIZONS:
            local = next(float(r["probability"]) for r in rows if r["neighbour_country"] == country and r["event"] == "local_transmission" and r["horizon"] == horizon)
            imported = next(float(r["probability"]) for r in rows if r["neighbour_country"] == country and r["event"] == "imported_case" and r["horizon"] == horizon)
            assert local <= imported, (country, horizon, local, imported)
    for event in ("imported_case", "local_transmission"):
        for horizon, _ in HORIZONS:
            values = [float(r["probability"]) for r in rows if r["neighbour_country"] in P29 and r["event"] == event and r["horizon"] == horizon]
            aggregate = next(float(r["probability"]) for r in rows if r["neighbour_country"] == "ANY_NEIGHBOUR" and r["event"] == event and r["horizon"] == horizon)
            assert max(values) <= aggregate <= sum(values), (event, horizon, values, aggregate)


def main() -> None:
    rows = build_rows()
    validate(rows)
    output = Path("forecasts/spread/2026-08-03_full.csv")
    output.parent.mkdir(parents=True, exist_ok=True)
    if output.exists():
        version = 2
        while output.with_name(f"2026-08-03_full_v{version}.csv").exists():
            version += 1
        output = output.with_name(f"2026-08-03_full_v{version}.csv")
    with output.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=HEADER)
        writer.writeheader()
        writer.writerows(rows)
    print(f"validated {len(rows)} rows: {output}")
    for row in rows:
        if row["horizon"] == "+4" and row["event"] == "imported_case":
            print(row["neighbour_country"], row["probability"])


if __name__ == "__main__":
    main()
