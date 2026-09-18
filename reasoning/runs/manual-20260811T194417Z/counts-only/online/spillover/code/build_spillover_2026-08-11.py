"""Build and validate the 2026-08-11 BDBV neighbour-spillover forecast."""
from __future__ import annotations

import csv
import math
from collections import defaultdict
from pathlib import Path

FORECAST_DATE = "2026-08-11"
ANCHOR_DATE = "2026-08-09"
SOURCES = "DRC;Uganda"
HORIZONS = [("+1", "2026-08-16", 7), ("+2", "2026-08-23", 14),
            ("+3", "2026-08-30", 21), ("+4", "2026-09-06", 28)]

# Cumulative, expert-elicited probabilities.  Inputs are deliberately kept
# separate from the aggregate, which is recalculated below rather than entered.
PROBABILITIES = {
    "Republic of the Congo": {"imported_case": [.07, .13, .19, .25], "local_transmission": [.03, .05, .08, .11]},
    "Central African Republic": {"imported_case": [.03, .05, .08, .11], "local_transmission": [.01, .02, .03, .04]},
    "South Sudan": {"imported_case": [.06, .12, .17, .22], "local_transmission": [.02, .04, .06, .09]},
    "Rwanda": {"imported_case": [.06, .11, .16, .21], "local_transmission": [.02, .04, .06, .09]},
    "Burundi": {"imported_case": [.04, .08, .12, .16], "local_transmission": [.02, .03, .05, .07]},
    "Tanzania": {"imported_case": [.05, .10, .15, .19], "local_transmission": [.02, .04, .06, .08]},
    "Zambia": {"imported_case": [.03, .06, .09, .12], "local_transmission": [.01, .02, .03, .04]},
    "Angola": {"imported_case": [.02, .03, .05, .07], "local_transmission": [.01, .01, .02, .02]},
    "Kenya": {"imported_case": [.02, .04, .06, .09], "local_transmission": [.01, .01, .02, .03]},
}

HEADER = ["forecast_date", "anchor_date", "days_from_anchor", "source_countries",
          "neighbour_country", "event", "horizon", "horizon_date", "probability"]


def validate() -> None:
    assert len(PROBABILITIES) == 9
    for country, events in PROBABILITIES.items():
        for event, values in events.items():
            assert len(values) == 4, (country, event)
            assert all(0 <= p <= 1 for p in values), (country, event)
            assert values == sorted(values), (country, event)
        assert all(local <= imported for local, imported in zip(
            events["local_transmission"], events["imported_case"])), country


def aggregate(event: str, index: int) -> float:
    # Approximate independence; shared regional shocks make this an approximation.
    values = [country[event][index] for country in PROBABILITIES.values()]
    result = 1 - math.prod(1 - value for value in values)
    assert max(values) <= result <= sum(values)
    return result


def main() -> None:
    validate()
    rows: list[dict[str, str]] = []
    for country, events in PROBABILITIES.items():
        for event in ("imported_case", "local_transmission"):
            for index, (horizon, horizon_date, days) in enumerate(HORIZONS):
                rows.append(dict(zip(HEADER, [FORECAST_DATE, ANCHOR_DATE, str(days), SOURCES,
                    country, event, horizon, horizon_date, f"{events[event][index]:.2f}"])))
    for event in ("imported_case", "local_transmission"):
        values = [aggregate(event, index) for index in range(4)]
        assert values == sorted(values)
        for (horizon, horizon_date, days), value in zip(HORIZONS, values):
            rows.append(dict(zip(HEADER, [FORECAST_DATE, ANCHOR_DATE, str(days), SOURCES,
                "ANY_NEIGHBOUR", event, horizon, horizon_date, f"{value:.2f}"])))
    assert len(rows) == 80
    target = Path("forecasts/spread/2026-08-11_full.csv")
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=HEADER)
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    main()
