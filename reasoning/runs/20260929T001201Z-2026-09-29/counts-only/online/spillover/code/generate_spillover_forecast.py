#!/usr/bin/env python3
"""Generate the 2026-09-29 DRC-to-neighbour BDBV forecast.

The model is an expert-elicited rare-event hazard model.  It derives the
common outbreak-pressure multiplier from the DRC repository series and
combines it with explicit country weights and local-transmission factors.
No forecast probability is entered as an output value by hand.
"""

from __future__ import annotations

import csv
import math
from datetime import date, datetime, timedelta, timezone
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
FORECAST_DATE = date.fromisoformat("2026-09-29")
ISSUE_TIME = datetime.fromisoformat("2026-09-29T08:48:40+00:00")
CUTOFF_DATE = ISSUE_TIME.date()
DRC_SERIES = ROOT / "data/processed/DRC_numerical_data_daily.csv"
OUTPUT_DIR = ROOT / "forecasts/spread"

HEADER = [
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
EVENTS = ("imported_case", "local_transmission")

# Judgment parameter: baseline weekly importation hazard for a country with
# weight 1.0 at the reference DRC pressure.  It is calibrated only as an
# explicit expert prior for this four-week, confirmed-case observation task.
BASE_WEEKLY_IMPORT_HAZARD = 0.130

# Judgment parameter: reference level for the two-week mean of new confirmed
# DRC cases.  The pressure signal is bounded to avoid a single reporting
# backlog producing an extreme forecast multiplier.
PRESSURE_REFERENCE_WEEKLY_CASES = 450.0
PRESSURE_MIN = 0.75
PRESSURE_MAX = 1.50

# Country weights encode only population-level spillover drivers: adjacency
# to the active eastern/northeastern DRC geography, cross-border connectivity,
# realized importation precedent, WHO concern designations, and countervailing
# readiness/surveillance.  They are not measured movement volumes.
# local_factor is the ratio of the local-transmission event hazard to the
# imported-case event hazard; it includes onward-generation and detection.
COUNTRY_PARAMETERS = {
    "Uganda": {"import_weight": 1.05, "local_factor": 0.24},
    "South Sudan": {"import_weight": 1.00, "local_factor": 0.38},
    "Central African Republic": {"import_weight": 0.82, "local_factor": 0.34},
    "Rwanda": {"import_weight": 0.80, "local_factor": 0.30},
    "Burundi": {"import_weight": 0.58, "local_factor": 0.30},
    "Republic of the Congo": {"import_weight": 0.52, "local_factor": 0.26},
    "Tanzania": {"import_weight": 0.50, "local_factor": 0.25},
    "Zambia": {"import_weight": 0.34, "local_factor": 0.22},
    "Angola": {"import_weight": 0.25, "local_factor": 0.20},
}


def read_drc_rows() -> list[dict]:
    with DRC_SERIES.open(newline="") as handle:
        rows = []
        for row in csv.DictReader(handle):
            row_date = date.fromisoformat(row["date"])
            if row_date <= CUTOFF_DATE:
                rows.append(
                    {
                        "date": row_date,
                        "confirmed": int(row["national_cumulative_confirmed_cases"])
                        if row["national_cumulative_confirmed_cases"]
                        else None,
                        "deaths": int(row["national_cumulative_confirmed_deaths"])
                        if row["national_cumulative_confirmed_deaths"]
                        else None,
                    }
                )
    if not rows:
        raise RuntimeError("No DRC observations on or before the cutoff")
    return sorted(rows, key=lambda row: row["date"])


def latest_value(rows: list[dict], metric: str, at_or_before: date) -> tuple[date, int]:
    eligible = [row for row in rows if row["date"] <= at_or_before and row[metric] is not None]
    if not eligible:
        raise RuntimeError(f"No {metric} observation on or before {at_or_before}")
    selected = max(eligible, key=lambda row: row["date"])
    return selected["date"], selected[metric]


def value_on(rows: list[dict], metric: str, target: date) -> int | None:
    for row in rows:
        if row["date"] == target:
            return row[metric]
    return None


def anchor_and_pressure(rows: list[dict]) -> tuple[date, int, int, float, list[int]]:
    case_date, anchor_cases = latest_value(rows, "confirmed", CUTOFF_DATE)
    death_date, anchor_deaths = latest_value(rows, "deaths", CUTOFF_DATE)
    anchor_date = max(case_date, death_date)
    if case_date != anchor_date and value_on(rows, "confirmed", anchor_date) is not None:
        anchor_cases = value_on(rows, "confirmed", anchor_date)  # type: ignore[assignment]
    if death_date != anchor_date and value_on(rows, "deaths", anchor_date) is not None:
        anchor_deaths = value_on(rows, "deaths", anchor_date)  # type: ignore[assignment]

    increments = []
    for weeks_back in (2, 1):
        end_date = anchor_date - timedelta(days=7 * (weeks_back - 1))
        start_date = end_date - timedelta(days=7)
        end_value = value_on(rows, "confirmed", end_date)
        start_value = value_on(rows, "confirmed", start_date)
        if end_value is None or start_value is None:
            raise RuntimeError(
                f"Need confirmed values exactly 7 days apart for {start_date} to {end_date}"
            )
        increments.append(end_value - start_value)

    mean_increment = sum(increments) / len(increments)
    pressure = mean_increment / PRESSURE_REFERENCE_WEEKLY_CASES
    pressure = max(PRESSURE_MIN, min(PRESSURE_MAX, pressure))
    return anchor_date, anchor_cases, anchor_deaths, pressure, increments


def next_sundays() -> list[date]:
    days_until_sunday = (6 - FORECAST_DATE.weekday()) % 7
    if days_until_sunday == 0:
        days_until_sunday = 7
    first = FORECAST_DATE + timedelta(days=days_until_sunday)
    return [first + timedelta(days=7 * offset) for offset in range(4)]


def cumulative_probability(weekly_hazard: float, days: int) -> float:
    return 1.0 - math.exp(-weekly_hazard * days / 7.0)


def output_path() -> Path:
    base = OUTPUT_DIR / f"{FORECAST_DATE.isoformat()}_full.csv"
    if not base.exists():
        return base
    version = 2
    while True:
        candidate = OUTPUT_DIR / f"{FORECAST_DATE.isoformat()}_full_v{version}.csv"
        if not candidate.exists():
            return candidate
        version += 1


def rounded_probability(probability: float) -> str:
    return f"{probability:.3f}"


def build_rows() -> tuple[list[dict], dict]:
    rows = read_drc_rows()
    anchor_date, anchor_cases, anchor_deaths, pressure, increments = anchor_and_pressure(rows)
    sundays = next_sundays()
    country_probabilities: dict[str, dict[str, list[float]]] = {}
    for country, params in COUNTRY_PARAMETERS.items():
        import_hazard = BASE_WEEKLY_IMPORT_HAZARD * params["import_weight"] * pressure
        local_hazard = import_hazard * params["local_factor"]
        country_probabilities[country] = {
            "imported_case": [
                cumulative_probability(import_hazard, horizon)
                for horizon in [(sunday - anchor_date).days for sunday in sundays]
            ],
            "local_transmission": [
                cumulative_probability(local_hazard, horizon)
                for horizon in [(sunday - anchor_date).days for sunday in sundays]
            ],
        }

    aggregate_probabilities = {
        event: [
            1.0
            - math.prod(1.0 - country_probabilities[country][event][index]
                       for country in COUNTRY_PARAMETERS)
            for index in range(4)
        ]
        for event in EVENTS
    }

    output_rows: list[dict] = []
    for country in (*COUNTRY_PARAMETERS.keys(), "ANY_NEIGHBOUR"):
        probability_set = (
            aggregate_probabilities if country == "ANY_NEIGHBOUR" else country_probabilities[country]
        )
        for event in EVENTS:
            for index, sunday in enumerate(sundays):
                output_rows.append(
                    {
                        "forecast_date": FORECAST_DATE.isoformat(),
                        "anchor_date": anchor_date.isoformat(),
                        "days_from_anchor": str((sunday - anchor_date).days),
                        "source_countries": "DRC",
                        "neighbour_country": country,
                        "event": event,
                        "horizon": f"+{index + 1}",
                        "horizon_date": sunday.isoformat(),
                        "probability": rounded_probability(probability_set[event][index]),
                    }
                )

    metadata = {
        "anchor_date": anchor_date,
        "anchor_cases": anchor_cases,
        "anchor_deaths": anchor_deaths,
        "pressure": pressure,
        "weekly_increments": increments,
        "sundays": sundays,
        "country_probabilities": country_probabilities,
        "aggregate_probabilities": aggregate_probabilities,
    }
    return output_rows, metadata


def validate(output_rows: list[dict], metadata: dict) -> None:
    if len(output_rows) != 80:
        raise AssertionError(f"Expected 80 rows, got {len(output_rows)}")
    if list(output_rows[0]) != HEADER:
        raise AssertionError("Header/order mismatch")
    values = {(row["neighbour_country"], row["event"], row["horizon"]): float(row["probability"]) for row in output_rows}
    for key, probability in values.items():
        if not 0.0 <= probability <= 1.0:
            raise AssertionError(f"Out-of-range probability: {key}={probability}")
    for country in (*COUNTRY_PARAMETERS.keys(), "ANY_NEIGHBOUR"):
        for event in EVENTS:
            series = [values[(country, event, f"+{horizon}")] for horizon in range(1, 5)]
            if series != sorted(series):
                raise AssertionError(f"Non-monotonic series: {country}/{event}")
        for horizon in range(1, 5):
            imported = values[(country, "imported_case", f"+{horizon}")]
            local = values[(country, "local_transmission", f"+{horizon}")]
            if local > imported:
                raise AssertionError(f"Local exceeds imported: {country}/+{horizon}")
    for event in EVENTS:
        for horizon in range(1, 5):
            country_values = [
                values[(country, event, f"+{horizon}")] for country in COUNTRY_PARAMETERS
            ]
            aggregate = values[("ANY_NEIGHBOUR", event, f"+{horizon}")]
            if not max(country_values) <= aggregate <= min(1.0, sum(country_values)):
                raise AssertionError(f"Aggregate bounds failed: {event}/+{horizon}")
    if any(row["source_countries"] != "DRC" for row in output_rows):
        raise AssertionError("Source country field is not DRC")
    if "DRC" in {row["neighbour_country"] for row in output_rows}:
        raise AssertionError("DRC was emitted as a target")


def main() -> None:
    output_rows, metadata = build_rows()
    validate(output_rows, metadata)
    path = output_path()
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=HEADER)
        writer.writeheader()
        writer.writerows(output_rows)
    print(f"output={path}")
    print(f"anchor_date={metadata['anchor_date']} confirmed={metadata['anchor_cases']} deaths={metadata['anchor_deaths']}")
    print(f"weekly_increments={metadata['weekly_increments']} pressure={metadata['pressure']:.6f}")
    print("aggregate_imported=" + ",".join(f"{value:.6f}" for value in metadata["aggregate_probabilities"]["imported_case"]))
    print("aggregate_local=" + ",".join(f"{value:.6f}" for value in metadata["aggregate_probabilities"]["local_transmission"]))


if __name__ == "__main__":
    main()
