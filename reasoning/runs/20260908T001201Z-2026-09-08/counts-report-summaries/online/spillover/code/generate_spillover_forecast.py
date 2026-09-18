#!/usr/bin/env python3
"""Generate the 2026-09-08 BDBV neighbour spillover forecast.

The country probabilities are transparent expert-judgement inputs.  The script
uses the frozen processed series to establish the anchor and computes the
requested cumulative aggregate probabilities.
"""

from __future__ import annotations

import csv
import datetime as dt
import math
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
FORECAST_DATE = dt.date(2026, 9, 8)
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

# Cumulative probability by +1, +2, +3, +4 weekly horizon.  These are
# structural expert priors adjusted for the repository evidence described in
# the companion reasoning file; they are not fitted case-count forecasts.
IMPORTED = {
    "Republic of the Congo": [0.02, 0.03, 0.05, 0.07],
    "Central African Republic": [0.03, 0.05, 0.08, 0.11],
    "South Sudan": [0.05, 0.09, 0.13, 0.18],
    "Rwanda": [0.04, 0.08, 0.12, 0.15],
    "Burundi": [0.03, 0.06, 0.09, 0.12],
    "Tanzania": [0.03, 0.05, 0.08, 0.10],
    "Zambia": [0.02, 0.03, 0.05, 0.06],
    "Angola": [0.02, 0.03, 0.04, 0.05],
    "Kenya": [0.02, 0.03, 0.05, 0.06],
}
LOCAL = {
    "Republic of the Congo": [0.01, 0.02, 0.03, 0.04],
    "Central African Republic": [0.01, 0.02, 0.04, 0.05],
    "South Sudan": [0.02, 0.04, 0.06, 0.08],
    "Rwanda": [0.01, 0.03, 0.05, 0.06],
    "Burundi": [0.01, 0.02, 0.04, 0.05],
    "Tanzania": [0.01, 0.02, 0.03, 0.04],
    "Zambia": [0.01, 0.01, 0.02, 0.03],
    "Angola": [0.01, 0.01, 0.02, 0.02],
    "Kenya": [0.01, 0.02, 0.03, 0.04],
}


def latest_date(path: Path, date_column: str, skip_header: bool = True) -> dt.date:
    with path.open(newline="") as handle:
        rows = csv.reader(handle)
        if skip_header:
            next(rows, None)
        dates = [dt.date.fromisoformat(row[date_column]) for row in rows if row]
    return max(dates)


def first_available_output(directory: Path, stem: str) -> Path:
    candidate = directory / f"{stem}.csv"
    if not candidate.exists():
        return candidate
    version = 2
    while True:
        candidate = directory / f"{stem}_v{version}.csv"
        if not candidate.exists():
            return candidate
        version += 1


def rounded_probability(value: float) -> float:
    # Decimal formatting is used for output; this helper avoids binary noise
    # in the aggregate-bound checks.
    return float(f"{value:.2f}")


def main() -> None:
    drc_path = ROOT / "data/processed/DRC_numerical_data_daily.csv"
    uganda_path = ROOT / "data/processed/uganda/numerical_data_uganda_cases.csv"
    anchor = latest_date(drc_path, 1, skip_header=True)
    uganda_anchor = latest_date(uganda_path, 0, skip_header=True)
    if anchor != dt.date(2026, 9, 5):
        raise AssertionError(f"unexpected DRC anchor: {anchor}")
    if uganda_anchor != dt.date(2026, 7, 28):
        raise AssertionError(f"unexpected Uganda series end: {uganda_anchor}")

    horizon_dates = [
        dt.date(2026, 9, 13),
        dt.date(2026, 9, 20),
        dt.date(2026, 9, 27),
        dt.date(2026, 10, 4),
    ]
    rows: list[dict[str, str]] = []

    for country in NEIGHBOURS:
        for event, values in (("imported_case", IMPORTED[country]), ("local_transmission", LOCAL[country])):
            for index, probability in enumerate(values):
                rows.append(
                    {
                        "forecast_date": FORECAST_DATE.isoformat(),
                        "anchor_date": anchor.isoformat(),
                        "days_from_anchor": str((horizon_dates[index] - anchor).days),
                        "source_countries": SOURCE_COUNTRIES,
                        "neighbour_country": country,
                        "event": event,
                        "horizon": f"+{index + 1}",
                        "horizon_date": horizon_dates[index].isoformat(),
                        "probability": f"{probability:.2f}",
                    }
                )

    for event, values_by_country in (("imported_case", IMPORTED), ("local_transmission", LOCAL)):
        for index, horizon_date in enumerate(horizon_dates):
            aggregate = 1.0
            for country in NEIGHBOURS:
                aggregate *= 1.0 - values_by_country[country][index]
            probability = rounded_probability(1.0 - aggregate)
            rows.append(
                {
                    "forecast_date": FORECAST_DATE.isoformat(),
                    "anchor_date": anchor.isoformat(),
                    "days_from_anchor": str((horizon_date - anchor).days),
                    "source_countries": SOURCE_COUNTRIES,
                    "neighbour_country": "ANY_NEIGHBOUR",
                    "event": event,
                    "horizon": f"+{index + 1}",
                    "horizon_date": horizon_date.isoformat(),
                    "probability": f"{probability:.2f}",
                }
            )

    output_dir = ROOT / "forecasts/spread"
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = first_available_output(output_dir, FORECAST_DATE.isoformat() + "_full")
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
    with output_path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=header)
        writer.writeheader()
        writer.writerows(rows)

    # Self-checks use the unrounded country priors and the rounded aggregate
    # that is actually published.
    assert len(rows) == 80
    assert [row.keys() for row in rows[:1]][0] == set(header)
    for country in NEIGHBOURS:
        for event, values in (("imported_case", IMPORTED[country]), ("local_transmission", LOCAL[country])):
            assert all(0.0 <= x <= 1.0 for x in values)
            assert values == sorted(values)
            if event == "local_transmission":
                assert all(values[i] <= IMPORTED[country][i] for i in range(4))
    for event, values_by_country in (("imported_case", IMPORTED), ("local_transmission", LOCAL)):
        for index in range(4):
            aggregate = 1.0 - math.prod(1.0 - values_by_country[country][index] for country in NEIGHBOURS)
            published = rounded_probability(aggregate)
            country_values = [values_by_country[country][index] for country in NEIGHBOURS]
            assert max(country_values) <= published + 0.005
            assert published <= sum(country_values) + 0.005
    print(output_path)


if __name__ == "__main__":
    main()
