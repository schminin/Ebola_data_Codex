"""Independent structural and transform checks for the exported CSV."""

from __future__ import annotations

import csv
import re
import sys
from pathlib import Path


EXPECTED_HEADER = [
    "forecast_date", "anchor_date", "country", "metric", "quantity",
    "lo90", "lo80", "lo70", "lo60", "lo50", "lo40", "lo30", "lo20",
    "lo10", "median", "hi10", "hi20", "hi30", "hi40", "hi50", "hi60",
    "hi70", "hi80", "hi90",
]
VALUE_COLUMNS = EXPECTED_HEADER[5:]
RATE_PATTERN = re.compile(r"^\d+\.\d{3}$")
FACTOR_PATTERN = re.compile(r"^\d+\.\d{2}$")


def main() -> None:
    path = Path(sys.argv[1] if len(sys.argv) > 1 else "forecasts/underreporting/2026-10-06_full.csv")
    with path.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        assert reader.fieldnames == EXPECTED_HEADER
        rows = list(reader)

    assert len(rows) == 6
    assert [(row["metric"], row["quantity"]) for row in rows] == [
        (metric, quantity)
        for metric in ("cases", "deaths")
        for quantity in ("reporting_rate", "underreporting_rate", "underreporting_factor")
    ]
    assert all(row["forecast_date"] == "2026-10-06" for row in rows)
    assert all(row["anchor_date"] == "2026-10-02" for row in rows)
    assert all(row["country"] == "DRC" for row in rows)

    lookup = {(row["metric"], row["quantity"]): row for row in rows}
    for row in rows:
        raw_values = [row[column] for column in VALUE_COLUMNS]
        pattern = FACTOR_PATTERN if row["quantity"] == "underreporting_factor" else RATE_PATTERN
        assert all(pattern.fullmatch(value) for value in raw_values)
        values = [float(value) for value in raw_values]
        assert values == sorted(values)
        if row["quantity"] == "reporting_rate":
            assert all(0.0 < value <= 1.0 for value in values)
        elif row["quantity"] == "underreporting_rate":
            assert all(0.0 <= value < 1.0 for value in values)
        else:
            assert all(value >= 1.0 for value in values)

    for metric in ("cases", "deaths"):
        reporting = lookup[(metric, "reporting_rate")]
        underreporting = lookup[(metric, "underreporting_rate")]
        factor = lookup[(metric, "underreporting_factor")]
        for index, column in enumerate(VALUE_COLUMNS):
            reverse_column = VALUE_COLUMNS[-1 - index]
            rate = float(reporting[reverse_column])
            under = float(underreporting[column])
            multiplicative = float(factor[column])
            # Both rates are rounded to 0.001. The reciprocal tolerance also
            # includes factor rounding (0.005) and propagation of rate rounding.
            assert abs(under - (1.0 - rate)) <= 0.0011
            tolerance = 0.0051 + 0.00051 / (rate * rate)
            assert abs(multiplicative - (1.0 / rate)) <= tolerance

    print(f"validated={path}; rows=6; header=exact; domains/order/transforms=pass")


if __name__ == "__main__":
    main()
