"""Validate schema, ordering, ranges, and transform coherence of the nowcast."""

import csv
from pathlib import Path


PATH = Path("forecasts/underreporting/2026-09-29_full.csv")
QUANTILES = [
    "lo90", "lo80", "lo70", "lo60", "lo50", "lo40", "lo30", "lo20", "lo10",
    "median",
    "hi10", "hi20", "hi30", "hi40", "hi50", "hi60", "hi70", "hi80", "hi90",
]
HEADER = ["forecast_date", "anchor_date", "country", "metric", "quantity", *QUANTILES]


def close(actual, expected, tolerance):
    return abs(actual - expected) <= tolerance


def main():
    with PATH.open(newline="") as handle:
        reader = csv.DictReader(handle)
        assert reader.fieldnames == HEADER, reader.fieldnames
        rows = list(reader)
    assert len(rows) == 6
    assert {(r["metric"], r["quantity"]) for r in rows} == {
        (m, q) for m in ("cases", "deaths")
        for q in ("reporting_rate", "underreporting_rate", "underreporting_factor")
    }
    grouped = {(r["metric"], r["quantity"]): r for r in rows}
    for row in rows:
        numbers = [float(row[x]) for x in QUANTILES]
        assert numbers == sorted(numbers), (row["metric"], row["quantity"], numbers)
        if row["quantity"] == "reporting_rate":
            assert all(0 < x <= 1 for x in numbers)
        elif row["quantity"] == "underreporting_rate":
            assert all(0 <= x < 1 for x in numbers)
        else:
            assert all(x >= 1 for x in numbers)
    for metric in ("cases", "deaths"):
        report = [float(grouped[(metric, "reporting_rate")][q]) for q in QUANTILES]
        under = [float(grouped[(metric, "underreporting_rate")][q]) for q in QUANTILES]
        factor = [float(grouped[(metric, "underreporting_factor")][q]) for q in QUANTILES]
        for i in range(len(QUANTILES)):
            mirrored = len(QUANTILES) - i - 1
            assert close(under[i], 1 - report[mirrored], 0.0011)
            assert close(factor[i], 1 / report[mirrored], 0.011)
    print("PASS: exact header, 6 rows, valid ranges, ordering, and rounded transforms")


if __name__ == "__main__":
    main()
