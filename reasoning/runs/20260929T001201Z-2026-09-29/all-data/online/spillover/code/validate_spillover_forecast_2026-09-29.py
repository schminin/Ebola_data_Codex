"""Validate the generated 2026-09-29 spillover CSV against task invariants."""

from __future__ import annotations

import csv
import datetime as dt
import math
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
CSV_PATH = ROOT / "forecasts/spread/2026-09-29_full.csv"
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
HORIZONS = ["+1", "+2", "+3", "+4"]
EVENTS = ["imported_case", "local_transmission"]
HEADER = [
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


def main() -> None:
    with CSV_PATH.open(newline="") as handle:
        reader = csv.DictReader(handle)
        assert reader.fieldnames == HEADER, reader.fieldnames
        rows = list(reader)

    assert len(rows) == 80, len(rows)
    expected_dates = [dt.date(2026, 10, d) for d in (4, 11, 18, 25)]
    values = {}
    for row in rows:
        p = float(row["probability"])
        assert 0.0 <= p <= 1.0, row
        assert row["forecast_date"] == "2026-09-29"
        assert row["anchor_date"] == "2026-09-26"
        assert row["source_countries"] == "DRC"
        assert row["horizon"] in HORIZONS
        hidx = HORIZONS.index(row["horizon"])
        assert dt.date.fromisoformat(row["horizon_date"]) == expected_dates[hidx]
        assert int(row["days_from_anchor"]) == (expected_dates[hidx] - dt.date(2026, 9, 26)).days
        assert row["probability"] == f"{p:.3f}"
        key = (row["neighbour_country"], row["event"], row["horizon"])
        assert key not in values, key
        values[key] = p

    assert set(r["neighbour_country"] for r in rows) == set(NEIGHBOURS) | {"ANY_NEIGHBOUR"}
    assert set(r["event"] for r in rows) == set(EVENTS)
    assert "DRC" not in set(r["neighbour_country"] for r in rows)

    for country in NEIGHBOURS:
        for event in EVENTS:
            sequence = [values[(country, event, h)] for h in HORIZONS]
            assert sequence == sorted(sequence), (country, event, sequence)
        for h in HORIZONS:
            assert values[(country, "local_transmission", h)] <= values[(country, "imported_case", h)]

    for event in EVENTS:
        for h in HORIZONS:
            country_values = [values[(c, event, h)] for c in NEIGHBOURS]
            aggregate = values[("ANY_NEIGHBOUR", event, h)]
            assert max(country_values) <= aggregate <= min(1.0, sum(country_values) + 1e-12), (
                event,
                h,
                country_values,
                aggregate,
            )
            expected_independence = 1.0 - math.prod(1.0 - p for p in country_values)
            assert abs(aggregate - expected_independence) <= 0.0011, (event, h)

    print(f"validated {CSV_PATH.relative_to(ROOT)}: {len(rows)} rows, header and coherence checks passed")


if __name__ == "__main__":
    main()
