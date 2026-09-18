"""Build the 2026-08-03 neighbouring-country BDBV spillover forecast.

The country-level +4 week probabilities are elicited structural priors after
allocation by the documented exposure strata.  Intermediate weeks use a
constant discrete hazard: p(t)=1-(1-p4)**(t/4).  The aggregate compounds the
unrounded country probabilities under an approximate-independence assumption.
"""

from __future__ import annotations

import csv
import math
from datetime import date
from pathlib import Path

FORECAST_DATE = date(2026, 8, 3)
ANCHOR_DATE = date(2026, 8, 1)
SOURCE_COUNTRIES = "DRC;Uganda"
HORIZONS = [date(2026, 8, 9), date(2026, 8, 16), date(2026, 8, 23), date(2026, 8, 30)]

# +4 week cumulative probabilities.  These are structural priors, not observed
# movement volumes; the evidence and their allocation are recorded in the
# companion reasoning note.
P4 = {
    "Republic of the Congo": {"imported_case": 0.04, "local_transmission": 0.02},
    "Central African Republic": {"imported_case": 0.08, "local_transmission": 0.03},
    "South Sudan": {"imported_case": 0.16, "local_transmission": 0.07},
    "Rwanda": {"imported_case": 0.12, "local_transmission": 0.04},
    "Burundi": {"imported_case": 0.04, "local_transmission": 0.015},
    "Tanzania": {"imported_case": 0.05, "local_transmission": 0.03},
    "Zambia": {"imported_case": 0.03, "local_transmission": 0.012},
    "Angola": {"imported_case": 0.025, "local_transmission": 0.01},
    "Kenya": {"imported_case": 0.025, "local_transmission": 0.01},
}


def cumulative_probability(p4: float, week: int) -> float:
    """Compound a constant weekly hazard to the requested weekly horizon."""
    return 1 - (1 - p4) ** (week / 4)


def check(rows: list[dict[str, object]]) -> None:
    countries = list(P4)
    assert len(rows) == (len(countries) + 1) * 2 * 4
    assert set(rows[0]) - {"_raw_probability"} == {
        "forecast_date", "anchor_date", "days_from_anchor", "source_countries",
        "neighbour_country", "event", "horizon", "horizon_date", "probability",
    }
    for country in countries:
        for event in ("imported_case", "local_transmission"):
            series = [r for r in rows if r["neighbour_country"] == country and r["event"] == event]
            assert len(series) == 4
            vals = [float(r["_raw_probability"]) for r in series]
            assert all(0 <= p <= 1 for p in vals)
            assert vals == sorted(vals)
        imports = [float(r["_raw_probability"]) for r in rows if r["neighbour_country"] == country and r["event"] == "imported_case"]
        locals_ = [float(r["_raw_probability"]) for r in rows if r["neighbour_country"] == country and r["event"] == "local_transmission"]
        assert all(l <= i for l, i in zip(locals_, imports))
    for event in ("imported_case", "local_transmission"):
        for week in range(1, 5):
            vals = [cumulative_probability(P4[country][event], week) for country in countries]
            aggregate = next(float(r["_raw_probability"]) for r in rows if r["neighbour_country"] == "ANY_NEIGHBOUR" and r["event"] == event and r["horizon"] == f"+{week}")
            assert max(vals) <= aggregate <= sum(vals)


def main() -> None:
    rows: list[dict[str, object]] = []
    for country, events in P4.items():
        for event, p4 in events.items():
            for week, horizon_date in enumerate(HORIZONS, 1):
                raw = cumulative_probability(p4, week)
                rows.append({
                    "forecast_date": FORECAST_DATE.isoformat(),
                    "anchor_date": ANCHOR_DATE.isoformat(),
                    "days_from_anchor": (horizon_date - ANCHOR_DATE).days,
                    "source_countries": SOURCE_COUNTRIES,
                    "neighbour_country": country,
                    "event": event,
                    "horizon": f"+{week}",
                    "horizon_date": horizon_date.isoformat(),
                    "probability": f"{raw:.2f}",
                    "_raw_probability": raw,
                })
    for event in ("imported_case", "local_transmission"):
        for week, horizon_date in enumerate(HORIZONS, 1):
            ps = [cumulative_probability(events[event], week) for events in P4.values()]
            raw = 1 - math.prod(1 - p for p in ps)
            rows.append({
                "forecast_date": FORECAST_DATE.isoformat(),
                "anchor_date": ANCHOR_DATE.isoformat(),
                "days_from_anchor": (horizon_date - ANCHOR_DATE).days,
                "source_countries": SOURCE_COUNTRIES,
                "neighbour_country": "ANY_NEIGHBOUR",
                "event": event,
                "horizon": f"+{week}",
                "horizon_date": horizon_date.isoformat(),
                "probability": f"{raw:.2f}",
                "_raw_probability": raw,
            })
    check(rows)
    output = Path("forecasts/spread/2026-08-03_full.csv")
    output.parent.mkdir(parents=True, exist_ok=True)
    fields = [field for field in rows[0] if field != "_raw_probability"]
    with output.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)
    print(output)
    for row in rows:
        if row["neighbour_country"] == "ANY_NEIGHBOUR" and row["horizon"] == "+4":
            print(row["event"], row["probability"], f"raw={row['_raw_probability']:.6f}")


if __name__ == "__main__":
    main()
