"""Generate the 2026-10-06 BDBV neighbour spillover forecast.

The model is an auditable rare-event calibration.  It uses the repository DRC
series for the anchor and recent source pressure, then applies explicitly
named country-level hazard and onward-transmission judgements.  It is not a
clinical or operational model.
"""

from __future__ import annotations

import csv
import json
import math
from datetime import date, datetime, timedelta, timezone
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
RUN_CONTEXT = ROOT / "run-context.json"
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

# Judgement parameters.  hazard_per_day is the conditional daily hazard for
# an officially observed new case before the common DRC source-pressure
# multiplier.  It reflects proximity, movement, precedent and controls.
COUNTRY_PARAMETERS = {
    "South Sudan": {
        "hazard_per_day": 0.0330,
        "local_multiplier": 0.40,
        "driver": "Dungu/Haut-Uele is on the South Sudan-facing side; WHO identifies South Sudan as the highest-risk neighbour because of connectivity; humanitarian need and a 65% readiness score are counterweights.",
    },
    "Uganda": {
        "hazard_per_day": 0.0280,
        "local_multiplier": 0.50,
        "driver": "Active Ituri/North Kivu transmission meets the strongest direct repository mobility evidence (seven Uganda-facing PoEs, 4,357 mean daily passengers) and the realized 2026 DRC-linked Ugandan episode (15 imported and 5 local cases); the episode ended and border readiness/control are counterweights.",
    },
    "Rwanda": {
        "hazard_per_day": 0.0210,
        "local_multiplier": 0.35,
        "driver": "North Kivu remains active and WHO forecasting places several high-risk DRC zones on the Uganda/South Sudan/Rwanda interfaces; the 94% readiness score is a strong counterweight, so local transmission is lower conditional on importation.",
    },
    "Tanzania": {
        "hazard_per_day": 0.0120,
        "local_multiplier": 0.30,
        "driver": "Great Lakes connectivity and direct adjacency create structural exposure, but South Kivu has had no recent confirmed case and there is no comparable country-level movement denominator; WHO readiness is 53%.",
    },
    "Central African Republic": {
        "hazard_per_day": 0.0105,
        "local_multiplier": 0.35,
        "driver": "The newer Sud-Ubangi/Bulu signal is nearer the CAR interface than the southern borders, while displacement, insecurity and low 38% readiness raise uncertainty; no comparable direct flow denominator or realized importation is recorded.",
    },
    "Burundi": {
        "hazard_per_day": 0.0090,
        "local_multiplier": 0.30,
        "driver": "Great Lakes trade, family and displacement links keep a nonzero structural risk, but no active South-Kivu signal or realized 2026 importation is recorded; readiness data are unavailable, so the estimate is conservative.",
    },
    "Zambia": {
        "hazard_per_day": 0.0045,
        "local_multiplier": 0.25,
        "driver": "Direct-border risk is low because current repository activity is concentrated in the east and north rather than the Zambia interface; no realized importation is recorded and WHO readiness is 70%.",
    },
    "Angola": {
        "hazard_per_day": 0.0026,
        "local_multiplier": 0.22,
        "driver": "Adjacency leaves a nonzero floor, but no current western/southern DRC pressure signal, comparable flow denominator or realized importation is recorded; WHO readiness is 64%.",
    },
    "Republic of the Congo": {
        "hazard_per_day": 0.0026,
        "local_multiplier": 0.28,
        "driver": "Adjacency leaves a nonzero floor, but current DRC activity and available mobility evidence are far to the east and northeast; no realized importation is recorded and WHO readiness is 50%.",
    },
}

# Common-source adjustment: damp the deviation of the latest seven-day
# confirmed-case increment from a round 400-case reference.  This keeps the
# national count a source-pressure covariate rather than treating it as a
# clean incidence denominator.
REFERENCE_7D_CASES = 400.0
SOURCE_PRESSURE_DAMPING = 0.25
SOURCE_PRESSURE_MIN = 0.85
SOURCE_PRESSURE_MAX = 1.20


def parse_date(value: str) -> date:
    return datetime.strptime(value, "%Y-%m-%d").date()


def next_free_path(directory: Path, forecast_date: str) -> Path:
    base = directory / f"{forecast_date}_full.csv"
    if not base.exists():
        return base
    version = 2
    while True:
        candidate = directory / f"{forecast_date}_full_v{version}.csv"
        if not candidate.exists():
            return candidate
        version += 1


def read_series() -> list[dict[str, str]]:
    with DRC_SERIES.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def main() -> None:
    run_context = json.loads(RUN_CONTEXT.read_text(encoding="utf-8"))
    forecast_date = run_context["forecast_date"]
    cutoff = datetime.fromisoformat(run_context["issue_time_utc"].replace("Z", "+00:00"))
    cutoff_date = cutoff.date()

    rows = read_series()
    eligible = [r for r in rows if parse_date(r["date"]) <= cutoff_date]
    anchor_row = max(
        (r for r in eligible if r["national_cumulative_confirmed_cases"] or r["national_cumulative_confirmed_deaths"]),
        key=lambda r: parse_date(r["date"]),
    )
    anchor_date = parse_date(anchor_row["date"])
    anchor_cases = int(anchor_row["national_cumulative_confirmed_cases"])
    anchor_deaths = int(anchor_row["national_cumulative_confirmed_deaths"])

    seven_days_prior = [r for r in eligible if parse_date(r["date"]) <= anchor_date - timedelta(days=7)]
    prior_row = max(seven_days_prior, key=lambda r: parse_date(r["date"]))
    recent_7d_cases = anchor_cases - int(prior_row["national_cumulative_confirmed_cases"])
    source_pressure = 1.0 + SOURCE_PRESSURE_DAMPING * (recent_7d_cases / REFERENCE_7D_CASES - 1.0)
    source_pressure = max(SOURCE_PRESSURE_MIN, min(SOURCE_PRESSURE_MAX, source_pressure))

    forecast_day = parse_date(forecast_date)
    horizon_dates = []
    cursor = forecast_day + timedelta(days=1)
    while len(horizon_dates) < 4:
        if cursor.weekday() == 6:  # Sunday
            horizon_dates.append(cursor)
        cursor += timedelta(days=1)

    horizons = []
    for index, horizon_date in enumerate(horizon_dates, start=1):
        horizons.append(
            {
                "horizon": f"+{index}",
                "horizon_date": horizon_date,
                "days_from_anchor": (horizon_date - anchor_date).days,
                "days_after_cutoff": (horizon_date - cutoff_date).days,
            }
        )

    probabilities: dict[tuple[str, str, str], float] = {}
    for country in NEIGHBOURS:
        params = COUNTRY_PARAMETERS[country]
        for h in horizons:
            t = h["days_after_cutoff"]
            imported = 1.0 - math.exp(-params["hazard_per_day"] * source_pressure * t)
            local = imported * params["local_multiplier"]
            probabilities[(country, "imported_case", h["horizon"])] = round(imported, 3)
            probabilities[(country, "local_transmission", h["horizon"])] = round(local, 3)

    # Independence is used only for the aggregate.  It is auditable and
    # satisfies the requested bounds, but shared regional drivers may make it
    # optimistic when risks are positively correlated.
    for event in ("imported_case", "local_transmission"):
        for h in horizons:
            country_ps = [probabilities[(c, event, h["horizon"])] for c in NEIGHBOURS]
            aggregate = 1.0 - math.prod(1.0 - p for p in country_ps)
            probabilities[("ANY_NEIGHBOUR", event, h["horizon"])] = round(aggregate, 3)

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    output_path = next_free_path(OUTPUT_DIR, forecast_date)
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
    with output_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(header)
        for country in NEIGHBOURS + ["ANY_NEIGHBOUR"]:
            for event in ("imported_case", "local_transmission"):
                for h in horizons:
                    value = probabilities[(country, event, h["horizon"])]
                    writer.writerow(
                        [
                            forecast_date,
                            anchor_date.isoformat(),
                            h["days_from_anchor"],
                            "DRC",
                            country,
                            event,
                            h["horizon"],
                            h["horizon_date"].isoformat(),
                            f"{value:.3f}",
                        ]
                    )

    print(json.dumps({
        "output": str(output_path.relative_to(ROOT)),
        "forecast_date": forecast_date,
        "cutoff": cutoff.isoformat(),
        "anchor_date": anchor_date.isoformat(),
        "anchor_cases": anchor_cases,
        "anchor_deaths": anchor_deaths,
        "prior_7d_date": prior_row["date"],
        "recent_7d_cases": recent_7d_cases,
        "source_pressure": source_pressure,
        "horizons": [
            {**h, "horizon_date": h["horizon_date"].isoformat()}
            for h in horizons
        ],
    }, indent=2))


if __name__ == "__main__":
    main()
