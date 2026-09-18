"""Build and validate the 2026-07-28 BDBV neighbouring-country forecast.

The endpoint risks are an elicited structural-prior ranking documented in the
companion reasoning note.  Daily hazards only interpolate those endpoints;
they are not estimated from unobserved mobility data.
"""

from __future__ import annotations

import csv
import math
from collections import Counter
from datetime import date
from pathlib import Path


FORECAST_DATE = date(2026, 7, 28)
ANCHOR_DATE = date(2026, 7, 25)
SOURCE_COUNTRIES = "DRC;Uganda"
OUT = Path("forecasts/spread/2026-07-28_full.csv")
FIELDS = [
    "forecast_date", "anchor_date", "days_from_anchor", "source_countries",
    "neighbour_country", "event", "horizon", "horizon_date", "probability",
]
HORIZONS = [
    ("+1", date(2026, 8, 2)),
    ("+2", date(2026, 8, 9)),
    ("+3", date(2026, 8, 16)),
    ("+4", date(2026, 8, 23)),
]

# Four-week cumulative endpoints, selected independently for this run using
# source intensity plus only documented geography; see reasoning note.
ENDPOINTS = {
    "Rwanda": {"imported_case": 0.17, "local_transmission": 0.08},
    "Tanzania": {"imported_case": 0.15, "local_transmission": 0.07},
    "Burundi": {"imported_case": 0.14, "local_transmission": 0.06},
    "South Sudan": {"imported_case": 0.12, "local_transmission": 0.05},
    "Central African Republic": {"imported_case": 0.09, "local_transmission": 0.04},
    "Zambia": {"imported_case": 0.07, "local_transmission": 0.03},
    "Kenya": {"imported_case": 0.06, "local_transmission": 0.03},
    "Republic of the Congo": {"imported_case": 0.05, "local_transmission": 0.02},
    "Angola": {"imported_case": 0.04, "local_transmission": 0.02},
}


def interpolate(endpoint: float, days: int) -> float:
    """Constant-hazard cumulative interpolation to the 29-day endpoint."""
    hazard = -math.log1p(-endpoint) / 29
    return round(1 - math.exp(-hazard * days), 2)


def validate(rows: list[dict[str, str]]) -> None:
    assert len(rows) == 80
    assert list(rows[0]) == FIELDS
    groups = Counter((r["neighbour_country"], r["event"]) for r in rows)
    assert all(n == 4 for n in groups.values()) and len(groups) == 20
    for r in rows:
        assert 0 <= float(r["probability"]) <= 1
    values = {(r["neighbour_country"], r["event"], r["horizon"]): float(r["probability"])
              for r in rows}
    countries = list(ENDPOINTS)
    for country in countries + ["ANY_NEIGHBOUR"]:
        for event in ("imported_case", "local_transmission"):
            series = [values[(country, event, h)] for h, _ in HORIZONS]
            assert series == sorted(series)
    for country in countries:
        for h, _ in HORIZONS:
            assert values[(country, "local_transmission", h)] <= values[(country, "imported_case", h)]
    for event in ("imported_case", "local_transmission"):
        for h, _ in HORIZONS:
            ps = [values[(country, event, h)] for country in countries]
            aggregate = values[("ANY_NEIGHBOUR", event, h)]
            assert max(ps) <= aggregate <= sum(ps)


def main() -> None:
    rows: list[dict[str, str]] = []
    individual: dict[tuple[str, str, str], float] = {}
    for country, events in ENDPOINTS.items():
        for event, endpoint in events.items():
            for horizon, horizon_date in HORIZONS:
                days = (horizon_date - ANCHOR_DATE).days
                probability = interpolate(endpoint, days)
                individual[(country, event, horizon)] = probability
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
            ps = [individual[(country, event, horizon)] for country in ENDPOINTS]
            probability = round(1 - math.prod(1 - p for p in ps), 2)
            rows.append({
                "forecast_date": FORECAST_DATE.isoformat(),
                "anchor_date": ANCHOR_DATE.isoformat(),
                "days_from_anchor": str((horizon_date - ANCHOR_DATE).days),
                "source_countries": SOURCE_COUNTRIES,
                "neighbour_country": "ANY_NEIGHBOUR",
                "event": event,
                "horizon": horizon,
                "horizon_date": horizon_date.isoformat(),
                "probability": f"{probability:.2f}",
            })
    validate(rows)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    print(f"wrote {OUT} ({len(rows)} rows)")
    for event in ("imported_case", "local_transmission"):
        print(event, [r["probability"] for r in rows if r["neighbour_country"] == "ANY_NEIGHBOUR" and r["event"] == event])


if __name__ == "__main__":
    main()
