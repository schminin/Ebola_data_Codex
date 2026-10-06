"""Generate the 2026-10-06 DRC-to-neighbour BDBV spillover forecast.

This is a population-level, reported-event hazard model.  Its inputs are the
frozen DRC cumulative series and documented expert-prior parameters below.
It deliberately contains no operational biological, diagnostic, or clinical
instructions.
"""

from __future__ import annotations

import csv
import math
from datetime import date, timedelta
from pathlib import Path


# Frozen pipeline contract.
FORECAST_DATE = date(2026, 10, 6)
ISSUE_TIME_UTC = "2026-10-06T14:39:38Z"
SOURCE_COUNTRY = "DRC"
INPUT = Path("data/processed/DRC_numerical_data_daily.csv")
OUTPUT = Path("forecasts/spread/2026-10-06_full.csv")

# Named model judgements.  BASE_WEEKLY_IMPORT_HAZARD is an elicited hazard for
# a country with weight 1 at the reference DRC weekly reported-case pressure.
# The weights combine geographic proximity to active DRC areas, cross-border
# movement/connectivity, realised 2026 Uganda precedent, probability that an
# event is officially observed, and high-level preparedness counterweights.
BASE_WEEKLY_IMPORT_HAZARD = 0.115
PRESSURE_REFERENCE_WEEKLY_CASES = 450.0
PRESSURE_MIN = 0.75
PRESSURE_MAX = 1.50
RECENT_WEEKS = 2
AGGREGATE_DEPENDENCE = "conditional_residual_independence"

# (country, import weight, local-event multiplier).  A multiplier is the
# relative hazard of an observed onward-generation event after accounting for
# importation, opportunity for spread, detection, and preparedness; it is <=1.
COUNTRY_PARAMETERS = [
    ("South Sudan", 1.20, 0.38),
    ("Uganda", 1.15, 0.20),
    ("Rwanda", 1.05, 0.30),
    ("Tanzania", 0.80, 0.28),
    ("Central African Republic", 0.55, 0.34),
    ("Burundi", 0.50, 0.28),
    ("Republic of the Congo", 0.40, 0.27),
    ("Zambia", 0.30, 0.22),
    ("Angola", 0.22, 0.20),
]
EVENTS = ("imported_case", "local_transmission")
HEADER = [
    "forecast_date", "anchor_date", "days_from_anchor", "source_countries",
    "neighbour_country", "event", "horizon", "horizon_date", "probability",
]


def read_anchor_and_weekly_increments() -> tuple[date, int, int, list[float]]:
    """Use only series entries on/before the frozen issue-time calendar date."""
    rows: dict[date, tuple[int, int]] = {}
    with INPUT.open(newline="") as handle:
        for row in csv.DictReader(handle):
            row_date = date.fromisoformat(row["date"])
            cases = row["national_cumulative_confirmed_cases"]
            deaths = row["national_cumulative_confirmed_deaths"]
            if row_date <= FORECAST_DATE and cases and deaths:
                rows[row_date] = (int(cases), int(deaths))
    if not rows:
        raise ValueError("No complete DRC confirmed-case/death row before cutoff")
    anchor_date = max(rows)
    anchor_cases, anchor_deaths = rows[anchor_date]

    increments = []
    for week_number in range(RECENT_WEEKS):
        end = anchor_date - timedelta(days=7 * week_number)
        start = end - timedelta(days=7)
        if start not in rows or end not in rows:
            raise ValueError(f"Missing complete weekly comparison: {start} to {end}")
        increments.append(rows[end][0] - rows[start][0])
    return anchor_date, anchor_cases, anchor_deaths, increments


def next_four_sundays() -> list[date]:
    first = FORECAST_DATE + timedelta(days=(6 - FORECAST_DATE.weekday()) % 7)
    if first <= FORECAST_DATE:  # retained for clarity if a Sunday forecast date is used
        first += timedelta(days=7)
    return [first + timedelta(days=7 * i) for i in range(4)]


def event_probability(weekly_hazard: float, days: int) -> float:
    return 1.0 - math.exp(-weekly_hazard * days / 7.0)


def rounded_probability(probability: float) -> str:
    return f"{probability:.3f}"


def validate(rows: list[dict[str, str]]) -> None:
    if len(rows) != 80 or list(rows[0]) != HEADER:
        raise AssertionError("unexpected row count or header")
    parsed: dict[tuple[str, str], list[float]] = {}
    for row in rows:
        probability = float(row["probability"])
        if not 0.0 <= probability <= 1.0:
            raise AssertionError("probability outside [0, 1]")
        if row["source_countries"] != "DRC" or row["neighbour_country"] == "DRC":
            raise AssertionError("incorrect source or target")
        parsed.setdefault((row["neighbour_country"], row["event"]), []).append(probability)
    for key, series in parsed.items():
        if series != sorted(series):
            raise AssertionError(f"non-monotone series: {key}")
    for country, _, _ in COUNTRY_PARAMETERS:
        imports = parsed[(country, "imported_case")]
        local = parsed[(country, "local_transmission")]
        if any(a > b for a, b in zip(local, imports)):
            raise AssertionError(f"local probability exceeds import probability: {country}")
    for event in EVENTS:
        aggregate = parsed[("ANY_NEIGHBOUR", event)]
        individual = [parsed[(country, event)] for country, _, _ in COUNTRY_PARAMETERS]
        for horizon_index, aggregate_probability in enumerate(aggregate):
            values = [series[horizon_index] for series in individual]
            if aggregate_probability < max(values) or aggregate_probability > min(1.0, sum(values)):
                raise AssertionError(f"aggregate bounds fail: {event}, {horizon_index + 1}")


def main() -> None:
    anchor_date, anchor_cases, anchor_deaths, increments = read_anchor_and_weekly_increments()
    mean_weekly_cases = sum(increments) / len(increments)
    pressure = max(PRESSURE_MIN, min(PRESSURE_MAX, mean_weekly_cases / PRESSURE_REFERENCE_WEEKLY_CASES))
    horizons = next_four_sundays()
    rows: list[dict[str, str]] = []
    unrounded: dict[tuple[str, str, int], float] = {}

    for country, weight, local_factor in COUNTRY_PARAMETERS:
        import_hazard = BASE_WEEKLY_IMPORT_HAZARD * weight * pressure
        for event, event_hazard in (
            ("imported_case", import_hazard),
            ("local_transmission", import_hazard * local_factor),
        ):
            for horizon_index, horizon_date in enumerate(horizons, start=1):
                days = (horizon_date - anchor_date).days
                probability = event_probability(event_hazard, days)
                unrounded[(country, event, horizon_index)] = probability
                rows.append({
                    "forecast_date": FORECAST_DATE.isoformat(),
                    "anchor_date": anchor_date.isoformat(),
                    "days_from_anchor": str(days),
                    "source_countries": SOURCE_COUNTRY,
                    "neighbour_country": country,
                    "event": event,
                    "horizon": f"+{horizon_index}",
                    "horizon_date": horizon_date.isoformat(),
                    "probability": rounded_probability(probability),
                })

    # Conditional on the shared DRC pressure signal, country residual events are
    # independent.  Thus P(any) = 1 - product(1 - P_i), with unrounded P_i.
    for event in EVENTS:
        for horizon_index, horizon_date in enumerate(horizons, start=1):
            no_event = math.prod(
                1.0 - unrounded[(country, event, horizon_index)]
                for country, _, _ in COUNTRY_PARAMETERS
            )
            probability = 1.0 - no_event
            days = (horizon_date - anchor_date).days
            rows.append({
                "forecast_date": FORECAST_DATE.isoformat(),
                "anchor_date": anchor_date.isoformat(),
                "days_from_anchor": str(days),
                "source_countries": SOURCE_COUNTRY,
                "neighbour_country": "ANY_NEIGHBOUR",
                "event": event,
                "horizon": f"+{horizon_index}",
                "horizon_date": horizon_date.isoformat(),
                "probability": rounded_probability(probability),
            })

    validate(rows)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=HEADER)
        writer.writeheader()
        writer.writerows(rows)

    print(f"anchor={anchor_date} confirmed={anchor_cases} deaths={anchor_deaths}")
    print(f"weekly_increments={increments} mean={mean_weekly_cases:.1f} pressure={pressure:.6f}")
    print(f"wrote={OUTPUT} rows={len(rows)} dependence={AGGREGATE_DEPENDENCE}")


if __name__ == "__main__":
    main()
