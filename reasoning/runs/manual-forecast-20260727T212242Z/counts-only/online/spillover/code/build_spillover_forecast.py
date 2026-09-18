"""Build and validate the 2026-07-27 BDBV neighbouring-country forecast."""
from __future__ import annotations

import csv
import math
from pathlib import Path

FORECAST_DATE = "2026-07-27"
ANCHOR_DATE = "2026-07-25"
SOURCES = "DRC;Uganda"
HORIZONS = [("+1", "2026-08-02", 8), ("+2", "2026-08-09", 15),
            ("+3", "2026-08-16", 22), ("+4", "2026-08-23", 29)]

# Four-week cumulative endpoints. They encode source pressure from the frozen
# counts-only series and a documented structural connectivity ranking; they are
# not estimates from missing origin-destination mobility data.
ENDPOINTS = {
    "imported_case": {
        "Rwanda": 0.16, "Tanzania": 0.14, "Burundi": 0.13,
        "South Sudan": 0.11, "Central African Republic": 0.08,
        "Kenya": 0.07, "Zambia": 0.06, "Republic of the Congo": 0.05,
        "Angola": 0.04,
    },
    "local_transmission": {
        "Rwanda": 0.07, "Tanzania": 0.06, "Burundi": 0.05,
        "South Sudan": 0.04, "Central African Republic": 0.03,
        "Kenya": 0.03, "Zambia": 0.03, "Republic of the Congo": 0.02,
        "Angola": 0.02,
    },
}

HEADER = ["forecast_date", "anchor_date", "days_from_anchor", "source_countries",
          "neighbour_country", "event", "horizon", "horizon_date", "probability"]


def probability_at_days(endpoint: float, days: int) -> float:
    """Constant daily hazard, transformed to cumulative probability."""
    hazard = -math.log1p(-endpoint) / 29
    return round(1 - math.exp(-hazard * days), 2)


def output_path() -> Path:
    base = Path("forecasts/spread") / f"{FORECAST_DATE}_full.csv"
    if not base.exists():
        return base
    version = 2
    while True:
        candidate = base.with_name(f"{FORECAST_DATE}_full_v{version}.csv")
        if not candidate.exists():
            return candidate
        version += 1


def build_rows() -> list[dict[str, str]]:
    rows: list[dict[str, str]] = []
    by_event_horizon: dict[tuple[str, str], list[float]] = {}
    for event, endpoints in ENDPOINTS.items():
        for country, endpoint in endpoints.items():
            for horizon, horizon_date, days in HORIZONS:
                probability = probability_at_days(endpoint, days)
                by_event_horizon.setdefault((event, horizon), []).append(probability)
                rows.append({
                    "forecast_date": FORECAST_DATE, "anchor_date": ANCHOR_DATE,
                    "days_from_anchor": str(days), "source_countries": SOURCES,
                    "neighbour_country": country, "event": event, "horizon": horizon,
                    "horizon_date": horizon_date, "probability": f"{probability:.2f}",
                })
    for event in ENDPOINTS:
        for horizon, horizon_date, days in HORIZONS:
            probabilities = by_event_horizon[(event, horizon)]
            aggregate = round(1 - math.prod(1 - p for p in probabilities), 2)
            rows.append({
                "forecast_date": FORECAST_DATE, "anchor_date": ANCHOR_DATE,
                "days_from_anchor": str(days), "source_countries": SOURCES,
                "neighbour_country": "ANY_NEIGHBOUR", "event": event,
                "horizon": horizon, "horizon_date": horizon_date,
                "probability": f"{aggregate:.2f}",
            })
    return rows


def validate(rows: list[dict[str, str]]) -> None:
    assert len(rows) == 80
    assert list(rows[0]) == HEADER
    countries = list(ENDPOINTS["imported_case"]) + ["ANY_NEIGHBOUR"]
    for country in countries:
        assert sum(r["neighbour_country"] == country for r in rows) == 8
        imports = [float(r["probability"]) for r in rows if r["neighbour_country"] == country and r["event"] == "imported_case"]
        locals_ = [float(r["probability"]) for r in rows if r["neighbour_country"] == country and r["event"] == "local_transmission"]
        assert imports == sorted(imports) and locals_ == sorted(locals_)
        assert all(0 <= p <= 1 for p in imports + locals_)
        assert all(l <= i for l, i in zip(locals_, imports))
    for event in ENDPOINTS:
        for horizon, _, _ in HORIZONS:
            neighbours = [float(r["probability"]) for r in rows if r["event"] == event and r["horizon"] == horizon and r["neighbour_country"] != "ANY_NEIGHBOUR"]
            aggregate = float(next(r["probability"] for r in rows if r["event"] == event and r["horizon"] == horizon and r["neighbour_country"] == "ANY_NEIGHBOUR"))
            assert max(neighbours) <= aggregate <= sum(neighbours)
            assert aggregate == round(1 - math.prod(1 - p for p in neighbours), 2)


rows = build_rows()
validate(rows)
path = output_path()
with path.open("w", newline="") as handle:
    writer = csv.DictWriter(handle, fieldnames=HEADER)
    writer.writeheader()
    writer.writerows(rows)
print(path)
