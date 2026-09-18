from __future__ import annotations

import csv
from datetime import date, timedelta
from pathlib import Path

FORECAST_DATE = date(2026, 8, 25)
ANCHOR_DATE = date(2026, 8, 20)
SOURCES = "DRC;Uganda"
NEIGHBOURS = [
    "Republic of the Congo", "Central African Republic", "South Sudan",
    "Rwanda", "Burundi", "Tanzania", "Zambia", "Angola", "Kenya",
]
PROBABILITIES = {
    "Republic of the Congo": {"imported_case": [0.11, 0.18, 0.25, 0.31], "local_transmission": [0.04, 0.08, 0.11, 0.15]},
    "Central African Republic": {"imported_case": [0.04, 0.08, 0.12, 0.16], "local_transmission": [0.01, 0.03, 0.04, 0.06]},
    "South Sudan": {"imported_case": [0.10, 0.17, 0.24, 0.29], "local_transmission": [0.03, 0.06, 0.10, 0.13]},
    "Rwanda": {"imported_case": [0.09, 0.16, 0.22, 0.27], "local_transmission": [0.03, 0.06, 0.09, 0.12]},
    "Burundi": {"imported_case": [0.07, 0.12, 0.18, 0.22], "local_transmission": [0.02, 0.04, 0.07, 0.09]},
    "Tanzania": {"imported_case": [0.08, 0.14, 0.20, 0.25], "local_transmission": [0.03, 0.05, 0.08, 0.11]},
    "Zambia": {"imported_case": [0.05, 0.09, 0.13, 0.17], "local_transmission": [0.01, 0.03, 0.05, 0.06]},
    "Angola": {"imported_case": [0.03, 0.05, 0.08, 0.11], "local_transmission": [0.01, 0.02, 0.03, 0.04]},
    "Kenya": {"imported_case": [0.04, 0.07, 0.10, 0.14], "local_transmission": [0.01, 0.02, 0.03, 0.04]},
}
HEADER = ["forecast_date", "anchor_date", "days_from_anchor", "source_countries", "neighbour_country", "event", "horizon", "horizon_date", "probability"]


def sunday_on_or_after(value: date) -> date:
    return value + timedelta(days=(6 - value.weekday()) % 7)


def build_rows():
    horizon_dates = [sunday_on_or_after(FORECAST_DATE) + timedelta(days=7 * i) for i in range(4)]
    rows = []
    for country in NEIGHBOURS:
        for event in ("imported_case", "local_transmission"):
            for index, probability in enumerate(PROBABILITIES[country][event]):
                horizon_date = horizon_dates[index]
                rows.append([FORECAST_DATE.isoformat(), ANCHOR_DATE.isoformat(), (horizon_date - ANCHOR_DATE).days, SOURCES, country, event, f"+{index + 1}", horizon_date.isoformat(), f"{probability:.2f}"])
    for event in ("imported_case", "local_transmission"):
        for index, horizon_date in enumerate(horizon_dates):
            any_probability = 1.0
            for country in NEIGHBOURS:
                any_probability *= 1 - PROBABILITIES[country][event][index]
            any_probability = round(1 - any_probability, 2)
            rows.append([FORECAST_DATE.isoformat(), ANCHOR_DATE.isoformat(), (horizon_date - ANCHOR_DATE).days, SOURCES, "ANY_NEIGHBOUR", event, f"+{index + 1}", horizon_date.isoformat(), f"{any_probability:.2f}"])
    return rows


def validate(rows):
    assert len(rows) == 80
    assert all(len(row) == len(HEADER) for row in rows)
    assert all(0 <= float(row[-1]) <= 1 for row in rows)
    assert all(date.fromisoformat(row[7]).weekday() == 6 for row in rows)
    by_country_event = {}
    for row in rows:
        by_country_event.setdefault((row[4], row[5]), []).append(float(row[-1]))
    assert all(values == sorted(values) for values in by_country_event.values())
    for country in NEIGHBOURS:
        imported = by_country_event[(country, "imported_case")]
        local = by_country_event[(country, "local_transmission")]
        assert all(local_value <= imported_value for local_value, imported_value in zip(local, imported))
    for event in ("imported_case", "local_transmission"):
        aggregate = by_country_event[("ANY_NEIGHBOUR", event)]
        for index, value in enumerate(aggregate):
            individual = [PROBABILITIES[country][event][index] for country in NEIGHBOURS]
            assert max(individual) <= value <= sum(individual)


rows = build_rows()
validate(rows)
output = Path("forecasts/spread/2026-08-25_full.csv")
output.parent.mkdir(parents=True, exist_ok=True)
if output.exists():
    raise SystemExit(f"refusing to overwrite {output}")
with output.open("w", newline="") as handle:
    writer = csv.writer(handle)
    writer.writerow(HEADER)
    writer.writerows(rows)
print(output)
for event in ("imported_case", "local_transmission"):
    print(event, [row[-1] for row in rows if row[4] == "ANY_NEIGHBOUR" and row[5] == event])
