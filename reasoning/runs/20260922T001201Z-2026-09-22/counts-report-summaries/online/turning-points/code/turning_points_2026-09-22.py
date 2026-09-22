#!/usr/bin/env python3
"""Write and validate the 2026-09-22 reported-curve regime forecast.

This formatter intentionally contains probabilities rather than a count model.  It
creates one labelled row for each country, metric, event, and Sunday endpoint and
checks the accounting identities required by the forecast specification.
"""

from __future__ import annotations

import csv
from datetime import date
from pathlib import Path


FORECAST_DATE = "2026-09-22"
EVENTS = (
    "continued_trend",
    "any_substantial_change",
    "plateau",
    "peak_decline",
    "reacceleration",
)
HORIZONS = {
    "+1": "2026-09-27",
    "+2": "2026-10-04",
    "+3": "2026-10-11",
    "+4": "2026-10-18",
}
ANCHORS = {
    "DRC": ("2026-09-19", {"cases": 7672, "deaths": 3699}),
    "Uganda": ("2026-07-28", {"cases": 20, "deaths": 2}),
}

# Each tuple is (continued trend, plateau, peak then decline, re-acceleration).
# The CSV's any_substantial_change is calculated from the final three values.
VECTORS = {
    "DRC": {
        "cases": {
            "+1": (0.51, 0.19, 0.17, 0.13),
            "+2": (0.45, 0.22, 0.20, 0.13),
            "+3": (0.43, 0.22, 0.23, 0.12),
            "+4": (0.43, 0.22, 0.24, 0.11),
        },
        "deaths": {
            "+1": (0.63, 0.15, 0.13, 0.09),
            "+2": (0.57, 0.18, 0.16, 0.09),
            "+3": (0.52, 0.19, 0.20, 0.09),
            "+4": (0.49, 0.20, 0.23, 0.08),
        },
    },
    "Uganda": {
        "cases": {
            "+1": (0.80, 0.03, 0.02, 0.15),
            "+2": (0.76, 0.04, 0.02, 0.18),
            "+3": (0.73, 0.04, 0.02, 0.21),
            "+4": (0.71, 0.05, 0.02, 0.22),
        },
        "deaths": {
            "+1": (0.90, 0.02, 0.01, 0.07),
            "+2": (0.87, 0.02, 0.01, 0.10),
            "+3": (0.85, 0.03, 0.01, 0.11),
            "+4": (0.83, 0.03, 0.02, 0.12),
        },
    },
}


def output_path() -> Path:
    base = Path("forecasts/turning_points") / f"{FORECAST_DATE}_full.csv"
    if not base.exists():
        return base
    version = 2
    while True:
        candidate = base.with_name(f"{FORECAST_DATE}_full_v{version}.csv")
        if not candidate.exists():
            return candidate
        version += 1


def make_rows() -> list[dict[str, str]]:
    rows = []
    for country, metrics in VECTORS.items():
        anchor_date, _ = ANCHORS[country]
        anchor = date.fromisoformat(anchor_date)
        for metric, horizons in metrics.items():
            for horizon, (continued, plateau, peak, reacceleration) in horizons.items():
                any_change = round(plateau + peak + reacceleration, 2)
                values = {
                    "continued_trend": continued,
                    "any_substantial_change": any_change,
                    "plateau": plateau,
                    "peak_decline": peak,
                    "reacceleration": reacceleration,
                }
                endpoint = HORIZONS[horizon]
                for event in EVENTS:
                    rows.append(
                        {
                            "forecast_date": FORECAST_DATE,
                            "anchor_date": anchor_date,
                            "days_from_anchor": str((date.fromisoformat(endpoint) - anchor).days),
                            "country": country,
                            "metric": metric,
                            "event": event,
                            "horizon": horizon,
                            "horizon_date": endpoint,
                            "probability": f"{values[event]:.2f}",
                        }
                    )
    return rows


def validate(rows: list[dict[str, str]]) -> None:
    grouped = {}
    for row in rows:
        assert 0 <= float(row["probability"]) <= 1, row
        key = (row["country"], row["metric"], row["horizon"])
        grouped.setdefault(key, {})[row["event"]] = float(row["probability"])
    assert len(rows) == 80
    assert all(sum(row["country"] == c for row in rows) == 40 for c in ANCHORS)
    for key, p in grouped.items():
        assert set(p) == set(EVENTS), key
        assert abs(p["continued_trend"] + p["any_substantial_change"] - 1) <= 0.01, key
        assert abs(p["any_substantial_change"] - p["plateau"] - p["peak_decline"] - p["reacceleration"]) <= 0.01, key
    for country in ANCHORS:
        for horizon in HORIZONS:
            deaths = grouped[(country, "deaths", horizon)]["any_substantial_change"]
            cases = grouped[(country, "cases", horizon)]["any_substantial_change"]
            assert deaths <= cases, (country, horizon, deaths, cases)


def main() -> None:
    rows = make_rows()
    validate(rows)
    destination = output_path()
    destination.parent.mkdir(parents=True, exist_ok=True)
    with destination.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print(destination)


if __name__ == "__main__":
    main()
