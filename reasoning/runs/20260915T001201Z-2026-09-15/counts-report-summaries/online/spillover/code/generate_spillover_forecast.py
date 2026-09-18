#!/usr/bin/env python3
"""Create and validate the 2026-09-15 four-week BDBV neighbour forecast."""
import csv
from datetime import date
from math import prod
from pathlib import Path

FORECAST_DATE = "2026-09-15"
ANCHOR_DATE = "2026-09-12"
SOURCES = "DRC;Uganda"
HORIZONS = [
    ("+1", "2026-09-20", 8),
    ("+2", "2026-09-27", 15),
    ("+3", "2026-10-04", 22),
    ("+4", "2026-10-11", 29),
]

# Cumulative marginal probabilities.  Country-specific scalings are documented
# as structural priors in the associated reasoning note.
P = {
    "South Sudan": {"imported_case": [.06, .11, .16, .21], "local_transmission": [.02, .04, .07, .10]},
    "Rwanda": {"imported_case": [.05, .09, .13, .17], "local_transmission": [.02, .04, .06, .08]},
    "Burundi": {"imported_case": [.04, .07, .10, .14], "local_transmission": [.01, .03, .05, .07]},
    "Central African Republic": {"imported_case": [.04, .07, .10, .13], "local_transmission": [.01, .02, .04, .05]},
    "Tanzania": {"imported_case": [.03, .06, .09, .11], "local_transmission": [.01, .02, .04, .05]},
    "Republic of the Congo": {"imported_case": [.03, .05, .07, .09], "local_transmission": [.01, .02, .03, .04]},
    "Kenya": {"imported_case": [.02, .04, .06, .08], "local_transmission": [.01, .02, .03, .04]},
    "Zambia": {"imported_case": [.02, .04, .05, .07], "local_transmission": [.01, .01, .02, .03]},
    "Angola": {"imported_case": [.01, .02, .04, .05], "local_transmission": [.01, .01, .02, .02]},
}

HEADER = ["forecast_date", "anchor_date", "days_from_anchor", "source_countries",
          "neighbour_country", "event", "horizon", "horizon_date", "probability"]

for country, events in P.items():
    for event, values in events.items():
        assert len(values) == 4 and all(0 <= x <= 1 for x in values)
        assert values == sorted(values), (country, event)
    assert all(a <= b for a, b in zip(events["local_transmission"], events["imported_case"]))

rows = []
for country in P:
    for event in ("imported_case", "local_transmission"):
        for ix, (horizon, horizon_date, days) in enumerate(HORIZONS):
            rows.append([FORECAST_DATE, ANCHOR_DATE, days, SOURCES, country, event,
                         horizon, horizon_date, f"{P[country][event][ix]:.2f}"])

for event in ("imported_case", "local_transmission"):
    for ix, (horizon, horizon_date, days) in enumerate(HORIZONS):
        country_values = [P[country][event][ix] for country in P]
        any_p = round(1 - prod(1 - x for x in country_values), 2)
        assert max(country_values) <= any_p <= round(sum(country_values), 2)
        rows.append([FORECAST_DATE, ANCHOR_DATE, days, SOURCES, "ANY_NEIGHBOUR", event,
                     horizon, horizon_date, f"{any_p:.2f}"])

assert len(rows) == 80
for event in ("imported_case", "local_transmission"):
    any_values = [float(r[-1]) for r in rows if r[4] == "ANY_NEIGHBOUR" and r[5] == event]
    assert any_values == sorted(any_values)

outdir = Path("forecasts/spread")
outdir.mkdir(parents=True, exist_ok=True)
out = outdir / f"{FORECAST_DATE}_full.csv"
version = 2
while out.exists():
    out = outdir / f"{FORECAST_DATE}_full_v{version}.csv"
    version += 1
with out.open("w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(HEADER)
    writer.writerows(rows)
print(out)
