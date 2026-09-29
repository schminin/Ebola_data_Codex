"""Generate the 2026-09-29 DRC-neighbour BDBV spillover forecast.

This is a deliberately simple, reproducible rare-event hazard model.  The
country scores and onward-transmission multipliers are elicited parameters;
the calculation, dates, anchor, source pressure and all output values are
computed here rather than entered as forecast values.
"""

from __future__ import annotations

import csv
import datetime as dt
import math
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
DRC_SERIES = ROOT / "data/processed/DRC_numerical_data_daily.csv"
OUTPUT_DIR = ROOT / "forecasts/spread"

FORECAST_DATE = dt.date(2026, 9, 29)
ISSUE_TIME_UTC = "2026-09-29T08:48:40Z"
SOURCE_COUNTRIES = "DRC"
NEIGHBOURS = [
    "Angola",
    "Burundi",
    "Central African Republic",
    "Republic of the Congo",
    "Rwanda",
    "South Sudan",
    "Tanzania",
    "Uganda",
    "Zambia",
]
EVENTS = ("imported_case", "local_transmission")
HORIZONS = ("+1", "+2", "+3", "+4")

# Judgment parameters.  Scores are a compact synthesis of the driver review
# documented in the companion Markdown file.  Higher scores mean higher
# population-level opportunity for an officially observed importation.
BASELINE_WEEKLY_IMPORT_HAZARD = 0.005
SCORE_TO_HAZARD_BETA = 0.70
PRESSURE_REFERENCE_WEEKLY_INCREMENT = 400.0
PRESSURE_FLOOR = 0.75
PRESSURE_CEILING = 1.25

# Relative onward-observation hazard after an importation.  Uganda is higher
# because the repository documents a realized importation episode with local
# cases in this outbreak; the other values reflect lower, uncertain onward
# establishment under country-specific readiness and surveillance differences.
EXPOSURE_SCORE = {
    "Angola": 1.8,
    "Burundi": 3.6,
    "Central African Republic": 3.8,
    "Republic of the Congo": 1.8,
    "Rwanda": 4.8,
    "South Sudan": 5.5,
    "Tanzania": 4.0,
    "Uganda": 5.2,
    "Zambia": 2.6,
}
LOCAL_HAZARD_MULTIPLIER = {
    "Angola": 0.22,
    "Burundi": 0.30,
    "Central African Republic": 0.33,
    "Republic of the Congo": 0.22,
    "Rwanda": 0.32,
    "South Sudan": 0.35,
    "Tanzania": 0.28,
    "Uganda": 0.45,
    "Zambia": 0.25,
}


def read_drc_series() -> list[dict[str, str]]:
    with DRC_SERIES.open(newline="") as handle:
        rows = list(csv.DictReader(handle))
    if not rows:
        raise ValueError("DRC series is empty")
    return rows


def latest_anchor(rows: list[dict[str, str]]) -> tuple[dt.date, int, int]:
    eligible = [
        r
        for r in rows
        if r["national_cumulative_confirmed_cases"]
        or r["national_cumulative_confirmed_deaths"]
    ]
    anchor = max(dt.date.fromisoformat(r["date"]) for r in eligible)
    row = next(r for r in eligible if dt.date.fromisoformat(r["date"]) == anchor)
    cases = int(row["national_cumulative_confirmed_cases"])
    deaths = int(row["national_cumulative_confirmed_deaths"])
    return anchor, cases, deaths


def latest_weekly_increment(rows: list[dict[str, str]], anchor: dt.date) -> int:
    by_date = {dt.date.fromisoformat(r["date"]): r for r in rows}
    prior_date = anchor - dt.timedelta(days=7)
    if prior_date not in by_date:
        raise ValueError(f"Missing exact seven-day comparison date: {prior_date}")
    current = int(by_date[anchor]["national_cumulative_confirmed_cases"])
    prior = int(by_date[prior_date]["national_cumulative_confirmed_cases"])
    return current - prior


def next_sundays(start: dt.date, count: int = 4) -> list[dt.date]:
    days = (6 - start.weekday()) % 7
    if days == 0:
        days = 7
    first = start + dt.timedelta(days=days)
    return [first + dt.timedelta(days=7 * i) for i in range(count)]


def probability(hazard_per_week: float, days_after_cutoff: int) -> float:
    return 1.0 - math.exp(-hazard_per_week * days_after_cutoff / 7.0)


def versioned_csv_path() -> Path:
    base = OUTPUT_DIR / f"{FORECAST_DATE.isoformat()}_full.csv"
    if not base.exists():
        return base
    version = 2
    while True:
        candidate = OUTPUT_DIR / f"{FORECAST_DATE.isoformat()}_full_v{version}.csv"
        if not candidate.exists():
            return candidate
        version += 1


def main() -> None:
    rows = read_drc_series()
    anchor, anchor_cases, anchor_deaths = latest_anchor(rows)
    weekly_increment = latest_weekly_increment(rows, anchor)
    pressure_multiplier = min(
        PRESSURE_CEILING,
        max(PRESSURE_FLOOR, weekly_increment / PRESSURE_REFERENCE_WEEKLY_INCREMENT),
    )

    horizon_dates = next_sundays(FORECAST_DATE)
    if horizon_dates != [
        dt.date(2026, 10, 4),
        dt.date(2026, 10, 11),
        dt.date(2026, 10, 18),
        dt.date(2026, 10, 25),
    ]:
        raise AssertionError("Unexpected Sunday horizon dates")

    country_probabilities: dict[tuple[str, str, str], float] = {}
    for country in NEIGHBOURS:
        import_hazard = (
            BASELINE_WEEKLY_IMPORT_HAZARD
            * math.exp(SCORE_TO_HAZARD_BETA * EXPOSURE_SCORE[country])
            * pressure_multiplier
        )
        local_hazard = import_hazard * LOCAL_HAZARD_MULTIPLIER[country]
        for horizon, horizon_date in zip(HORIZONS, horizon_dates):
            days_after_cutoff = (horizon_date - FORECAST_DATE).days
            for event, hazard in (
                ("imported_case", import_hazard),
                ("local_transmission", local_hazard),
            ):
                p = probability(hazard, days_after_cutoff)
                country_probabilities[(country, event, horizon)] = round(p, 3)

    out_rows: list[dict[str, str]] = []
    for country in NEIGHBOURS:
        for event in EVENTS:
            for horizon, horizon_date in zip(HORIZONS, horizon_dates):
                out_rows.append(
                    {
                        "forecast_date": FORECAST_DATE.isoformat(),
                        "anchor_date": anchor.isoformat(),
                        "days_from_anchor": str((horizon_date - anchor).days),
                        "source_countries": SOURCE_COUNTRIES,
                        "neighbour_country": country,
                        "event": event,
                        "horizon": horizon,
                        "horizon_date": horizon_date.isoformat(),
                        "probability": f"{country_probabilities[(country, event, horizon)]:.3f}",
                    }
                )

    # Approximate independence across neighbours.  Compute from the rounded
    # country probabilities so aggregate rows are exactly auditable from CSV.
    for event in EVENTS:
        for horizon, horizon_date in zip(HORIZONS, horizon_dates):
            p_values = [
                country_probabilities[(country, event, horizon)]
                for country in NEIGHBOURS
            ]
            aggregate = 1.0 - math.prod(1.0 - p for p in p_values)
            out_rows.append(
                {
                    "forecast_date": FORECAST_DATE.isoformat(),
                    "anchor_date": anchor.isoformat(),
                    "days_from_anchor": str((horizon_date - anchor).days),
                    "source_countries": SOURCE_COUNTRIES,
                    "neighbour_country": "ANY_NEIGHBOUR",
                    "event": event,
                    "horizon": horizon,
                    "horizon_date": horizon_date.isoformat(),
                    "probability": f"{aggregate:.3f}",
                }
            )

    output_path = versioned_csv_path()
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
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
        writer = csv.DictWriter(handle, fieldnames=header, lineterminator="\n")
        writer.writeheader()
        writer.writerows(out_rows)

    print(f"output={output_path.relative_to(ROOT)}")
    print(f"forecast_date={FORECAST_DATE.isoformat()} issue_time={ISSUE_TIME_UTC}")
    print(f"anchor_date={anchor.isoformat()} confirmed_cases={anchor_cases} confirmed_deaths={anchor_deaths}")
    print(f"recent_7d_confirmed_increment={weekly_increment} pressure_multiplier={pressure_multiplier:.6f}")


if __name__ == "__main__":
    main()
