#!/usr/bin/env python3
"""Generate the four-week BDBV neighbour spillover forecast.

The country probabilities are transparent, judgemental marginal probabilities
constrained by the evidence described in the companion reasoning note.  The
aggregate is the requested 1-product approximation, calculated from the
two-decimal country values so that the published CSV satisfies its rounded
value checks.
"""

from __future__ import annotations

import csv
import math
from datetime import date, timedelta
from pathlib import Path


FORECAST_DATE = date(2026, 9, 1)
ANCHOR_DATE = date(2026, 8, 30)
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

# Cumulative marginal probabilities by horizon (+1 ... +4).  These are
# deliberately small, differentiated structural-prior judgements, not case
# counts or a fitted incidence model.
IMPORTED = {
    "Republic of the Congo": [0.01, 0.02, 0.04, 0.06],
    "Central African Republic": [0.02, 0.04, 0.06, 0.08],
    "South Sudan": [0.04, 0.07, 0.10, 0.14],
    "Rwanda": [0.03, 0.06, 0.09, 0.12],
    "Burundi": [0.02, 0.04, 0.07, 0.10],
    "Tanzania": [0.02, 0.04, 0.06, 0.08],
    "Zambia": [0.01, 0.02, 0.03, 0.05],
    "Angola": [0.01, 0.02, 0.03, 0.04],
    "Kenya": [0.01, 0.02, 0.03, 0.04],
}
LOCAL = {
    "Republic of the Congo": [0.01, 0.01, 0.02, 0.03],
    "Central African Republic": [0.01, 0.02, 0.03, 0.04],
    "South Sudan": [0.01, 0.02, 0.04, 0.06],
    "Rwanda": [0.01, 0.02, 0.04, 0.05],
    "Burundi": [0.01, 0.02, 0.03, 0.04],
    "Tanzania": [0.01, 0.02, 0.03, 0.04],
    "Zambia": [0.01, 0.01, 0.02, 0.03],
    "Angola": [0.01, 0.01, 0.02, 0.02],
    "Kenya": [0.01, 0.01, 0.02, 0.03],
}


def horizon_dates() -> list[date]:
    # Next Sunday on or after the forecast date, then weekly Sundays.
    days_to_sunday = (6 - FORECAST_DATE.weekday()) % 7
    first = FORECAST_DATE + timedelta(days=days_to_sunday)
    return [first + timedelta(days=7 * i) for i in range(4)]


def aggregate(values: list[float]) -> float:
    return round(1.0 - math.prod(1.0 - p for p in values), 2)


def output_path() -> Path:
    directory = Path("forecasts/spread")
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
    dates = horizon_dates()
    rows: list[dict[str, str]] = []
    for country in NEIGHBOURS:
        for event, probabilities in (
            ("imported_case", IMPORTED[country]),
            ("local_transmission", LOCAL[country]),
        ):
            for i, probability in enumerate(probabilities):
                rows.append(
                    {
                        "forecast_date": FORECAST_DATE.isoformat(),
                        "anchor_date": ANCHOR_DATE.isoformat(),
                        "days_from_anchor": str((dates[i] - ANCHOR_DATE).days),
                        "source_countries": SOURCE_COUNTRIES,
                        "neighbour_country": country,
                        "event": event,
                        "horizon": f"+{i + 1}",
                        "horizon_date": dates[i].isoformat(),
                        "probability": f"{probability:.2f}",
                    }
                )

    for event, table in (("imported_case", IMPORTED), ("local_transmission", LOCAL)):
        for i, horizon_date in enumerate(dates):
            rows.append(
                {
                    "forecast_date": FORECAST_DATE.isoformat(),
                    "anchor_date": ANCHOR_DATE.isoformat(),
                    "days_from_anchor": str((horizon_date - ANCHOR_DATE).days),
                    "source_countries": SOURCE_COUNTRIES,
                    "neighbour_country": "ANY_NEIGHBOUR",
                    "event": event,
                    "horizon": f"+{i + 1}",
                    "horizon_date": horizon_date.isoformat(),
                    "probability": f"{aggregate([table[c][i] for c in NEIGHBOURS]):.2f}",
                }
            )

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
    path = output_path()
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=header)
        writer.writeheader()
        writer.writerows(rows)

    # Self-check the exact published representation.
    assert len(rows) == 80
    assert rows[0].keys() == set(header)
    by_key: dict[tuple[str, str], list[float]] = {}
    for row in rows:
        probability = float(row["probability"])
        assert 0.0 <= probability <= 1.0
        by_key.setdefault((row["neighbour_country"], row["event"]), []).append(probability)
    for country in NEIGHBOURS + ["ANY_NEIGHBOUR"]:
        assert len([r for r in rows if r["neighbour_country"] == country]) == 8
        for event in ("imported_case", "local_transmission"):
            curve = by_key[(country, event)]
            assert curve == sorted(curve)
    for country in NEIGHBOURS + ["ANY_NEIGHBOUR"]:
        imported = by_key[(country, "imported_case")]
        local = by_key[(country, "local_transmission")]
        assert all(l <= i for l, i in zip(local, imported))
    for event, table in (("imported_case", IMPORTED), ("local_transmission", LOCAL)):
        for i in range(4):
            individual = [round(table[c][i], 2) for c in NEIGHBOURS]
            any_value = by_key[("ANY_NEIGHBOUR", event)][i]
            assert max(individual) <= any_value <= sum(individual)
    print(path)
    for event in ("imported_case", "local_transmission"):
        print(event, by_key[("ANY_NEIGHBOUR", event)])


if __name__ == "__main__":
    main()
