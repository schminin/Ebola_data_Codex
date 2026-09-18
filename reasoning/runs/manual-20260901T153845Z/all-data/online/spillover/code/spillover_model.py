from csv import DictWriter
from datetime import date, timedelta
from pathlib import Path
from math import prod

forecast_date = date(2026, 9, 1)
anchor_date = date(2026, 8, 30)
horizons = [
    ("+1", date(2026, 9, 6)),
    ("+2", date(2026, 9, 13)),
    ("+3", date(2026, 9, 20)),
    ("+4", date(2026, 9, 27)),
]

countries = [
    ("Republic of the Congo", [0.01, 0.02, 0.03, 0.04], [0.01, 0.01, 0.02, 0.02]),
    ("Central African Republic", [0.03, 0.06, 0.09, 0.12], [0.01, 0.02, 0.03, 0.05]),
    ("South Sudan", [0.12, 0.23, 0.33, 0.43], [0.03, 0.07, 0.11, 0.16]),
    ("Rwanda", [0.08, 0.15, 0.22, 0.29], [0.02, 0.05, 0.08, 0.12]),
    ("Burundi", [0.05, 0.10, 0.15, 0.20], [0.02, 0.03, 0.05, 0.08]),
    ("Tanzania", [0.07, 0.13, 0.19, 0.25], [0.02, 0.04, 0.07, 0.10]),
    ("Zambia", [0.02, 0.04, 0.06, 0.08], [0.01, 0.02, 0.03, 0.04]),
    ("Angola", [0.01, 0.02, 0.03, 0.04], [0.01, 0.01, 0.02, 0.02]),
    ("Kenya", [0.04, 0.08, 0.11, 0.14], [0.01, 0.02, 0.04, 0.06]),
]

rows = []
for country, imported, local in countries:
    for event, values in (("imported_case", imported), ("local_transmission", local)):
        for i, (horizon, horizon_date) in enumerate(horizons):
            rows.append({
                "forecast_date": forecast_date.isoformat(),
                "anchor_date": anchor_date.isoformat(),
                "days_from_anchor": (horizon_date - anchor_date).days,
                "source_countries": "DRC;Uganda",
                "neighbour_country": country,
                "event": event,
                "horizon": horizon,
                "horizon_date": horizon_date.isoformat(),
                "probability": f"{values[i]:.2f}",
            })

for event, idx in (("imported_case", 1), ("local_transmission", 2)):
    for i, (horizon, horizon_date) in enumerate(horizons):
        values = [c[idx][i] for c in countries]
        any_p = 1 - prod(1 - p for p in values)
        rows.append({
            "forecast_date": forecast_date.isoformat(),
            "anchor_date": anchor_date.isoformat(),
            "days_from_anchor": (horizon_date - anchor_date).days,
            "source_countries": "DRC;Uganda",
            "neighbour_country": "ANY_NEIGHBOUR",
            "event": event,
            "horizon": horizon,
            "horizon_date": horizon_date.isoformat(),
            "probability": f"{any_p:.2f}",
        })

out_dir = Path("forecasts/spread")
out_dir.mkdir(parents=True, exist_ok=True)
base = out_dir / f"{forecast_date.isoformat()}_full.csv"
out = base
version = 2
while out.exists():
    out = out_dir / f"{forecast_date.isoformat()}_full_v{version}.csv"
    version += 1

with out.open("w", newline="") as fh:
    writer = DictWriter(fh, fieldnames=[
        "forecast_date", "anchor_date", "days_from_anchor", "source_countries",
        "neighbour_country", "event", "horizon", "horizon_date", "probability",
    ])
    writer.writeheader()
    writer.writerows(rows)

print(out)
for event, idx in (("imported_case", 1), ("local_transmission", 2)):
    print(event, [round(1 - prod(1 - c[idx][i] for c in countries), 4) for i in range(4)])
