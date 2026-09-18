from __future__ import annotations

import csv
import datetime as dt
from pathlib import Path


FORECAST_DATE = dt.date(2026, 9, 8)
ANCHOR_DATE = dt.date(2026, 9, 5)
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

# Cumulative, elicited rare-event probabilities by Sunday horizon. Values are
# set at full precision here and rounded to 2 dp when written.
IMPORTED = {
    "Republic of the Congo": [0.01, 0.02, 0.03, 0.05],
    "Central African Republic": [0.04, 0.08, 0.12, 0.16],
    "South Sudan": [0.15, 0.29, 0.41, 0.51],
    "Rwanda": [0.10, 0.19, 0.28, 0.36],
    "Burundi": [0.06, 0.12, 0.18, 0.24],
    "Tanzania": [0.08, 0.15, 0.22, 0.30],
    "Zambia": [0.02, 0.04, 0.06, 0.09],
    "Angola": [0.01, 0.02, 0.03, 0.05],
    "Kenya": [0.04, 0.08, 0.12, 0.16],
}

LOCAL = {
    "Republic of the Congo": [0.01, 0.01, 0.02, 0.03],
    "Central African Republic": [0.01, 0.03, 0.05, 0.07],
    "South Sudan": [0.04, 0.09, 0.15, 0.21],
    "Rwanda": [0.03, 0.07, 0.12, 0.17],
    "Burundi": [0.02, 0.04, 0.06, 0.10],
    "Tanzania": [0.02, 0.05, 0.08, 0.12],
    "Zambia": [0.01, 0.02, 0.03, 0.05],
    "Angola": [0.01, 0.01, 0.02, 0.03],
    "Kenya": [0.01, 0.02, 0.04, 0.07],
}


def sunday_horizons():
    d = FORECAST_DATE
    while d.weekday() != 6:
        d += dt.timedelta(days=1)
    return [(i + 1, d + dt.timedelta(days=7 * i)) for i in range(4)]


def rounded(x: float) -> float:
    return round(x + 1e-12, 2)


def any_neighbour(values, index):
    # Aggregate uses the country probabilities as entered above, then is
    # rounded for the labelled CSV.
    p = 1.0
    for country in NEIGHBOURS:
        p *= 1.0 - values[country][index]
    return rounded(1.0 - p)


def main():
    out_dir = Path("forecasts/spread")
    out_dir.mkdir(parents=True, exist_ok=True)
    stem = FORECAST_DATE.isoformat() + "_full"
    out = out_dir / (stem + ".csv")
    suffix = 2
    while out.exists():
        out = out_dir / (stem + f"_v{suffix}.csv")
        suffix += 1

    fields = [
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
    rows = []
    horizons = sunday_horizons()
    for country in NEIGHBOURS + ["ANY_NEIGHBOUR"]:
        for event, values in (("imported_case", IMPORTED), ("local_transmission", LOCAL)):
            for index, (h, date) in enumerate(horizons):
                p = (any_neighbour(values, index) if country == "ANY_NEIGHBOUR"
                     else rounded(values[country][index]))
                rows.append({
                    "forecast_date": FORECAST_DATE.isoformat(),
                    "anchor_date": ANCHOR_DATE.isoformat(),
                    "days_from_anchor": (date - ANCHOR_DATE).days,
                    "source_countries": SOURCE_COUNTRIES,
                    "neighbour_country": country,
                    "event": event,
                    "horizon": f"+{h}",
                    "horizon_date": date.isoformat(),
                    "probability": f"{p:.2f}",
                })
    with out.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
    print(out)
    for event, values in (("imported_case", IMPORTED), ("local_transmission", LOCAL)):
        print(event, [any_neighbour(values, i) for i in range(4)])


if __name__ == "__main__":
    main()
