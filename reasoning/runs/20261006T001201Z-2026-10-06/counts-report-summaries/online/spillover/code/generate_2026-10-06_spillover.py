#!/usr/bin/env python3
"""Generate and validate the 2026-10-06 DRC-neighbour BDBV forecast.

The model is intentionally a transparent population-level reporting/spillover
model. It uses only the repository DRC cumulative series for current counts.
"""

from __future__ import annotations

import csv
import math
from datetime import date, timedelta
from pathlib import Path


FORECAST_DATE = date(2026, 10, 6)
SOURCE = "DRC"
DRC_SERIES = Path("data/processed/DRC_numerical_data_daily.csv")
OUTPUT_DIR = Path("forecasts/spread")

# Named judgment/model parameters.
RECENT_WINDOW_DAYS = 14
CASE_RATE_REFERENCE = 60.0
DEATH_RATE_REFERENCE = 20.0
DEATH_PRESSURE_CAP = 2.0
CASE_PRESSURE_WEIGHT = 0.75
DEATH_PRESSURE_WEIGHT = 0.25
BASE_HAZARD_FRACTION = 0.10
LOCAL_RAMP_DAYS = 14.0

# import_multiplier combines border proximity of currently active DRC foci,
# mobility/corridor opportunity, the Uganda precedent, and countervailing
# readiness/PoE controls. local_establishment is the conditional probability
# of an observed onward generation after an observed imported event, before
# the time-to-onward-generation ramp is applied.
DRIVERS = {
    "Angola": {"import_multiplier": 0.32, "local_establishment": 0.22},
    "Burundi": {"import_multiplier": 1.40, "local_establishment": 0.35},
    "Central African Republic": {"import_multiplier": 1.70, "local_establishment": 0.38},
    "Republic of the Congo": {"import_multiplier": 1.05, "local_establishment": 0.30},
    "Rwanda": {"import_multiplier": 1.70, "local_establishment": 0.42},
    "South Sudan": {"import_multiplier": 3.00, "local_establishment": 0.45},
    "Tanzania": {"import_multiplier": 1.15, "local_establishment": 0.30},
    "Uganda": {"import_multiplier": 2.70, "local_establishment": 0.55},
    "Zambia": {"import_multiplier": 0.45, "local_establishment": 0.25},
}
NEIGHBOURS = [
    "Angola", "Burundi", "Central African Republic", "Republic of the Congo",
    "Rwanda", "South Sudan", "Tanzania", "Uganda", "Zambia",
]
EVENTS = ["imported_case", "local_transmission"]


def read_series():
    with DRC_SERIES.open(newline="") as fh:
        rows = list(csv.DictReader(fh))
    for row in rows:
        row["date_obj"] = date.fromisoformat(row["date"])
    return rows


def latest_anchor(rows):
    usable = [
        r for r in rows
        if r["date_obj"] <= FORECAST_DATE
        and (r["national_cumulative_confirmed_cases"] or r["national_cumulative_confirmed_deaths"])
    ]
    anchor_date = max(r["date_obj"] for r in usable)
    anchor = next(r for r in usable if r["date_obj"] == anchor_date)
    return anchor_date, anchor


def positive_daily_rate(rows, column, anchor_date):
    values = [
        (r["date_obj"], int(r[column])) for r in rows
        if r["date_obj"] <= anchor_date and r[column]
    ]
    end_date, end_value = values[-1]
    start_date, start_value = values[-(RECENT_WINDOW_DAYS + 1)]
    # Cumulative revisions are treated as reporting pressure; negative
    # increments are omitted from the pressure sum rather than interpreted as
    # negative transmission.
    increments = [max(0, values[i][1] - values[i - 1][1]) for i in range(1, len(values))]
    recent = increments[-RECENT_WINDOW_DAYS:]
    return sum(recent) / RECENT_WINDOW_DAYS, start_date, end_date, start_value, end_value


def first_four_sundays():
    days_until_sunday = (6 - FORECAST_DATE.weekday()) % 7
    if days_until_sunday == 0:
        days_until_sunday = 7
    first = FORECAST_DATE + timedelta(days=days_until_sunday)
    return [first + timedelta(days=7 * i) for i in range(4)]


def output_path():
    base = OUTPUT_DIR / f"{FORECAST_DATE.isoformat()}_full.csv"
    if not base.exists():
        return base
    version = 2
    while True:
        candidate = OUTPUT_DIR / f"{FORECAST_DATE.isoformat()}_full_v{version}.csv"
        if not candidate.exists():
            return candidate
        version += 1


def main():
    rows = read_series()
    anchor_date, anchor = latest_anchor(rows)
    case_rate, case_start, _, _, _ = positive_daily_rate(
        rows, "national_cumulative_confirmed_cases", anchor_date
    )
    death_rate, death_start, _, _, _ = positive_daily_rate(
        rows, "national_cumulative_confirmed_deaths", anchor_date
    )

    death_pressure = min(DEATH_PRESSURE_CAP, death_rate / DEATH_RATE_REFERENCE)
    pressure_index = (
        CASE_PRESSURE_WEIGHT * (case_rate / CASE_RATE_REFERENCE)
        + DEATH_PRESSURE_WEIGHT * death_pressure
    )
    base_daily_hazard = (case_rate / 1000.0) * BASE_HAZARD_FRACTION * pressure_index
    horizons = first_four_sundays()
    exposure_days = [(h - FORECAST_DATE).days for h in horizons]

    probabilities = {}
    for country, pars in DRIVERS.items():
        probabilities[country] = {event: [] for event in EVENTS}
        for days in exposure_days:
            imported = 1.0 - math.exp(-base_daily_hazard * pars["import_multiplier"] * days)
            ramp = 1.0 - math.exp(-days / LOCAL_RAMP_DAYS)
            local = imported * pars["local_establishment"] * ramp
            probabilities[country]["imported_case"].append(imported)
            probabilities[country]["local_transmission"].append(local)

    for event in EVENTS:
        probabilities["ANY_NEIGHBOUR"] = probabilities.get("ANY_NEIGHBOUR", {e: [] for e in EVENTS})
        probabilities["ANY_NEIGHBOUR"][event] = [
            1.0 - math.prod(1.0 - probabilities[c][event][i] for c in NEIGHBOURS)
            for i in range(4)
        ]

    path = output_path()
    header = [
        "forecast_date", "anchor_date", "days_from_anchor", "source_countries",
        "neighbour_country", "event", "horizon", "horizon_date", "probability",
    ]
    out_rows = []
    all_countries = NEIGHBOURS + ["ANY_NEIGHBOUR"]
    for country in all_countries:
        for event in EVENTS:
            for i, horizon_date in enumerate(horizons):
                value = probabilities[country][event][i]
                out_rows.append({
                    "forecast_date": FORECAST_DATE.isoformat(),
                    "anchor_date": anchor_date.isoformat(),
                    "days_from_anchor": (horizon_date - anchor_date).days,
                    "source_countries": SOURCE,
                    "neighbour_country": country,
                    "event": event,
                    "horizon": f"+{i + 1}",
                    "horizon_date": horizon_date.isoformat(),
                    "probability": f"{value:.3f}",
                })
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=header)
        writer.writeheader()
        writer.writerows(out_rows)

    validate(out_rows, all_countries, probabilities)
    print(f"output={path}")
    print(f"anchor_date={anchor_date.isoformat()} cases={anchor['national_cumulative_confirmed_cases']} deaths={anchor['national_cumulative_confirmed_deaths']}")
    print(f"case_rate={case_rate:.10f} death_rate={death_rate:.10f} case_window_start={case_start} death_window_start={death_start}")
    print(f"pressure_index={pressure_index:.10f} base_daily_hazard={base_daily_hazard:.10f}")
    print("horizons=" + ",".join(d.isoformat() for d in horizons))
    print("exposure_days=" + ",".join(map(str, exposure_days)))
    for country in NEIGHBOURS:
        vals = ",".join(f"{x:.6f}" for x in probabilities[country]["imported_case"])
        print(f"imported_raw[{country}]={vals}")
    for event in EVENTS:
        vals = ",".join(f"{x:.6f}" for x in probabilities["ANY_NEIGHBOUR"][event])
        print(f"any_raw[{event}]={vals}")


def validate(out_rows, all_countries, probabilities):
    assert len(out_rows) == 80, len(out_rows)
    assert {r["neighbour_country"] for r in out_rows} == set(all_countries)
    assert all(r["source_countries"] == SOURCE for r in out_rows)
    for r in out_rows:
        p = float(r["probability"])
        assert 0.0 <= p <= 1.0
    for country in all_countries:
        for event in EVENTS:
            ps = probabilities[country][event]
            assert all(ps[i] <= ps[i + 1] + 1e-12 for i in range(3))
    for country in all_countries:
        for i in range(4):
            assert probabilities[country]["local_transmission"][i] <= probabilities[country]["imported_case"][i] + 1e-12
    for event in EVENTS:
        for i in range(4):
            ps = [probabilities[c][event][i] for c in NEIGHBOURS]
            aggregate = probabilities["ANY_NEIGHBOUR"][event][i]
            assert max(ps) - 1e-12 <= aggregate <= min(1.0, sum(ps)) + 1e-12
    print("validation=PASS rows=80 bounds=PASS monotonicity=PASS local_le_imported=PASS aggregate_bounds=PASS")


if __name__ == "__main__":
    main()
