"""Generate the 2026-09-29 BDBV neighbour spillover forecast.

This is a transparent population-level rare-event model.  It uses the frozen
repository series for current DRC counts and named, qualitative country
modifiers for border proximity, movement corridors, realized importation
precedent, and countervailing preparedness/border controls.  It does not use
clinical or operational biological information.
"""

from __future__ import annotations

import csv
import json
import math
from datetime import date, datetime, timedelta, timezone
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
FORECAST_DATE = date(2026, 9, 29)
ISSUE_TIME = "2026-09-29T08:48:40Z"
SOURCE_COUNTRIES = "DRC"
DRC_SERIES = ROOT / "data/processed/DRC_numerical_data_daily.csv"
OUTPUT_DIR = ROOT / "forecasts/spread"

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

# These are named judgment parameters, not fitted country-specific estimates.
# Each multiplier is a compact synthesis of the evidence register in the
# accompanying reasoning file.  Higher values mean more opportunity for a
# detected importation from the active DRC epidemic; values below 1 indicate
# a relatively distant/indirect corridor after preparedness controls.
COUNTRY_PARAMETERS = {
    "South Sudan": {
        "import_multiplier": 2.80,
        "local_establishment": 0.45,
        "basis": "Dungu in Haut-Uele borders South Sudan; latest border-adjacent DRC expansion, northern corridors, and weak/uneven surveillance near Haut-Uele.",
    },
    "Uganda": {
        "import_multiplier": 2.60,
        "local_establishment": 0.55,
        "basis": "Direct eastern corridor and realized 2026 importation precedent with secondary transmission; no new Ugandan cases in the repository after 2026-06-21 is a counterweight.",
    },
    "Rwanda": {
        "import_multiplier": 1.65,
        "local_establishment": 0.42,
        "basis": "Direct North Kivu/Great Lakes connectivity and substantial movement; preparedness and border surveillance are counterweights.",
    },
    "Central African Republic": {
        "import_multiplier": 1.55,
        "local_establishment": 0.38,
        "basis": "Northern DRC pressure from active Bas-Uele/Haut-Uele/Sud-Ubangi areas and cross-border movement; no realized BDBV importation in this outbreak is a counterweight.",
    },
    "Burundi": {
        "import_multiplier": 1.40,
        "local_establishment": 0.35,
        "basis": "Great Lakes connection to North Kivu and eastern DRC movement; no current Burundi case signal and preparedness are counterweights.",
    },
    "Tanzania": {
        "import_multiplier": 1.15,
        "local_establishment": 0.30,
        "basis": "Lake/Great Lakes regional mobility and indirect Uganda/eastern-DRC links; no directly adjacent active DRC focus in the evidence and preparedness are counterweights.",
    },
    "Republic of the Congo": {
        "import_multiplier": 0.95,
        "local_establishment": 0.30,
        "basis": "Western river/trade connectivity and the northern DRC tail, but active foci are not directly adjacent and no realized importation is documented.",
    },
    "Zambia": {
        "import_multiplier": 0.45,
        "local_establishment": 0.25,
        "basis": "Land-border adjacency and regional mobility, but the southern route is distant from the newest active foci; no realized importation is documented.",
    },
    "Angola": {
        "import_multiplier": 0.32,
        "local_establishment": 0.22,
        "basis": "Land-border adjacency, but the active northern/eastern DRC foci are distant and no target-specific pathway or realized importation is documented.",
    },
}

# Judgment parameters controlling the conversion of the DRC reporting rate to
# a daily detected-importation hazard.  The rate scale is deliberately small:
# it represents detected cross-border events, not infections in transit.
RECENT_RATE_DAYS = 14
CASE_RATE_DENOMINATOR = 1000.0
BASE_HAZARD_FRACTION = 0.10
DEATH_PRESSURE_WEIGHT = 0.25
CASE_PRESSURE_WEIGHT = 1.0 - DEATH_PRESSURE_WEIGHT
REFERENCE_DEATH_RATE = 20.0
MAX_DEATH_PRESSURE = 2.0
LOCAL_RAMP_DAYS = 14.0


def read_drc_rows() -> list[dict[str, int | str]]:
    with DRC_SERIES.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    for row in rows:
        row["date_obj"] = date.fromisoformat(row["date"])
        cases = row["national_cumulative_confirmed_cases"].strip()
        deaths = row["national_cumulative_confirmed_deaths"].strip()
        row["cases"] = int(cases) if cases else None
        row["deaths"] = int(deaths) if deaths else None
    return rows


def latest_on_or_before(rows: list[dict], cutoff: date) -> dict:
    eligible = [row for row in rows if row["date_obj"] <= cutoff]
    if not eligible:
        raise ValueError("No DRC series row on or before cutoff")
    return max(eligible, key=lambda row: row["date_obj"])


def recent_daily_rate(rows: list[dict], field: str, n_days: int) -> float:
    rows = sorted(rows, key=lambda row: row["date_obj"])
    eligible = [
        row for row in rows
        if row["date_obj"] <= FORECAST_DATE and row[field] is not None
    ]
    window = eligible[-(n_days + 1) :]
    increments = []
    for previous, current in zip(window, window[1:]):
        increments.append(max(0, current[field] - previous[field]))
    if not increments:
        raise ValueError("Insufficient rows to calculate recent rate")
    return sum(increments) / len(increments)


def first_four_sundays(after: date) -> list[date]:
    days_until_sunday = (6 - after.weekday()) % 7
    if days_until_sunday == 0:
        days_until_sunday = 7
    first = after + timedelta(days=days_until_sunday)
    return [first + timedelta(days=7 * i) for i in range(4)]


def choose_output_path() -> Path:
    base = OUTPUT_DIR / f"{FORECAST_DATE.isoformat()}_full.csv"
    if not base.exists():
        return base
    version = 2
    while True:
        candidate = OUTPUT_DIR / f"{FORECAST_DATE.isoformat()}_full_v{version}.csv"
        if not candidate.exists():
            return candidate
        version += 1


def calculate() -> tuple[dict, list[dict]]:
    rows = read_drc_rows()
    anchor = latest_on_or_before(rows, FORECAST_DATE)
    case_rate = recent_daily_rate(rows, "cases", RECENT_RATE_DAYS)
    death_rate = recent_daily_rate(rows, "deaths", RECENT_RATE_DAYS)

    # Current reporting pressure combines the recent confirmed-case rate with
    # a bounded death-reporting signal.  This is a surveillance-pressure
    # proxy, not a severity estimate.
    death_pressure = min(MAX_DEATH_PRESSURE, death_rate / REFERENCE_DEATH_RATE)
    pressure_index = (
        CASE_PRESSURE_WEIGHT * (case_rate / 60.0)
        + DEATH_PRESSURE_WEIGHT * death_pressure
    )
    base_daily_hazard = (
        case_rate / CASE_RATE_DENOMINATOR * BASE_HAZARD_FRACTION * pressure_index
    )

    horizons = first_four_sundays(FORECAST_DATE)
    values: dict[tuple[str, str, int], float] = {}
    for country in NEIGHBOURS:
        params = COUNTRY_PARAMETERS[country]
        for horizon_number, horizon_date in enumerate(horizons, start=1):
            # The event window starts after the shared information cutoff, so
            # use days from forecast_date here, while retaining days_from_anchor
            # as the requested metadata field.
            days_after_cutoff = (horizon_date - FORECAST_DATE).days
            import_hazard = (
                base_daily_hazard
                * params["import_multiplier"]
                * days_after_cutoff
            )
            imported = 1.0 - math.exp(-import_hazard)
            local_ramp = 1.0 - math.exp(-days_after_cutoff / LOCAL_RAMP_DAYS)
            local = imported * params["local_establishment"] * local_ramp
            values[(country, "imported_case", horizon_number)] = imported
            values[(country, "local_transmission", horizon_number)] = local

    # Approximate conditional independence across countries.  Shared regional
    # drivers can make events positively correlated; the limitation is stated
    # in the reasoning file and the requested max/sum bounds are checked.
    for event in ("imported_case", "local_transmission"):
        for horizon_number in range(1, 5):
            country_values = [
                values[(country, event, horizon_number)] for country in NEIGHBOURS
            ]
            values[("ANY_NEIGHBOUR", event, horizon_number)] = 1.0 - math.prod(
                1.0 - value for value in country_values
            )

    output_rows = []
    for country in NEIGHBOURS + ["ANY_NEIGHBOUR"]:
        for event in ("imported_case", "local_transmission"):
            for horizon_number, horizon_date in enumerate(horizons, start=1):
                output_rows.append(
                    {
                        "forecast_date": FORECAST_DATE.isoformat(),
                        "anchor_date": anchor["date"],
                        "days_from_anchor": (horizon_date - anchor["date_obj"]).days,
                        "source_countries": SOURCE_COUNTRIES,
                        "neighbour_country": country,
                        "event": event,
                        "horizon": f"+{horizon_number}",
                        "horizon_date": horizon_date.isoformat(),
                        "probability": f"{values[(country, event, horizon_number)]:.3f}",
                    }
                )

    metadata = {
        "forecast_date": FORECAST_DATE.isoformat(),
        "issue_time": ISSUE_TIME,
        "anchor_date": anchor["date"],
        "anchor_confirmed_cases": anchor["cases"],
        "anchor_confirmed_deaths": anchor["deaths"],
        "recent_case_rate": case_rate,
        "recent_death_rate": death_rate,
        "pressure_index": pressure_index,
        "base_daily_hazard": base_daily_hazard,
        "horizons": [h.isoformat() for h in horizons],
        "days_after_cutoff": [(h - FORECAST_DATE).days for h in horizons],
        "values": values,
    }
    return metadata, output_rows


def validate(metadata: dict, output_rows: list[dict]) -> None:
    expected_header = [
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
    assert len(output_rows) == 80
    assert all(list(row) == expected_header for row in output_rows)
    all_countries = NEIGHBOURS + ["ANY_NEIGHBOUR"]
    assert {row["neighbour_country"] for row in output_rows} == set(all_countries)
    assert all(row["source_countries"] == "DRC" for row in output_rows)
    assert all(0.0 <= float(row["probability"]) <= 1.0 for row in output_rows)

    for country in all_countries:
        for event in ("imported_case", "local_transmission"):
            values = [
                float(row["probability"])
                for row in output_rows
                if row["neighbour_country"] == country and row["event"] == event
            ]
            assert values == sorted(values), (country, event, values)
        imported = [
            float(row["probability"])
            for row in output_rows
            if row["neighbour_country"] == country and row["event"] == "imported_case"
        ]
        local = [
            float(row["probability"])
            for row in output_rows
            if row["neighbour_country"] == country and row["event"] == "local_transmission"
        ]
        assert all(l <= i for l, i in zip(local, imported)), (country, local, imported)

    for event in ("imported_case", "local_transmission"):
        for horizon_number in range(1, 5):
            country_values = [
                float(next(row["probability"] for row in output_rows
                           if row["neighbour_country"] == country
                           and row["event"] == event
                           and row["horizon"] == f"+{horizon_number}"))
                for country in NEIGHBOURS
            ]
            aggregate = float(next(row["probability"] for row in output_rows
                                   if row["neighbour_country"] == "ANY_NEIGHBOUR"
                                   and row["event"] == event
                                   and row["horizon"] == f"+{horizon_number}"))
            assert max(country_values) <= aggregate + 1e-9
            assert aggregate <= min(1.0, sum(country_values)) + 1e-9


def main() -> None:
    metadata, output_rows = calculate()
    validate(metadata, output_rows)
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    output_path = choose_output_path()
    with output_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(output_rows[0]))
        writer.writeheader()
        writer.writerows(output_rows)
    print(json.dumps({
        "output": str(output_path.relative_to(ROOT)),
        "anchor_date": metadata["anchor_date"],
        "anchor_confirmed_cases": metadata["anchor_confirmed_cases"],
        "anchor_confirmed_deaths": metadata["anchor_confirmed_deaths"],
        "recent_case_rate": metadata["recent_case_rate"],
        "recent_death_rate": metadata["recent_death_rate"],
        "pressure_index": metadata["pressure_index"],
        "base_daily_hazard": metadata["base_daily_hazard"],
        "horizons": metadata["horizons"],
        "days_after_cutoff": metadata["days_after_cutoff"],
        "rows": len(output_rows),
    }, indent=2))


if __name__ == "__main__":
    main()
