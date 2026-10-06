#!/usr/bin/env python3
"""Contract checks for the 2026-10-06 turning-point CSV."""

import csv
import sys
from collections import defaultdict
from decimal import Decimal
from pathlib import Path


EXPECTED_HEADER = [
    "forecast_date",
    "anchor_date",
    "days_from_anchor",
    "country",
    "metric",
    "event",
    "horizon",
    "horizon_date",
    "probability",
]
EVENTS = {
    "continued_trend",
    "any_substantial_change",
    "plateau",
    "peak_decline",
    "reacceleration",
}


def main() -> None:
    path = Path(sys.argv[1])
    with path.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        assert reader.fieldnames == EXPECTED_HEADER
        rows = list(reader)
    assert len(rows) == 40
    assert {r["country"] for r in rows} == {"DRC"}
    assert {r["metric"] for r in rows} == {"cases", "deaths"}
    assert {r["event"] for r in rows} == EVENTS
    assert {r["horizon"] for r in rows} == {"+1", "+2", "+3", "+4"}
    assert len({(r["metric"], r["event"], r["horizon"]) for r in rows}) == 40

    grouped = defaultdict(dict)
    for row in rows:
        value = Decimal(row["probability"])
        assert Decimal("0") <= value <= Decimal("1")
        assert value.as_tuple().exponent == -2
        grouped[(row["metric"], row["horizon"])][row["event"]] = value
    for values in grouped.values():
        assert values["continued_trend"] + values["any_substantial_change"] == 1
        assert values["any_substantial_change"] == (
            values["plateau"] + values["peak_decline"] + values["reacceleration"]
        )
    print(f"PASS: {path} ({len(rows)} rows; all identities exact)")


if __name__ == "__main__":
    main()
