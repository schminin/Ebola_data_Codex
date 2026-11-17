#!/usr/bin/env python3
"""Validate schema, domains, ordering, and quantile transforms for the nowcast."""

from __future__ import annotations

import csv
import importlib.util
import json
import math
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
GENERATOR_PATH = ROOT / "reasoning/code/2026-11-17_underreporting.py"
EXPECTED_HEADER = [
    "forecast_date", "anchor_date", "country", "metric", "quantity",
    "lo90", "lo80", "lo70", "lo60", "lo50", "lo40", "lo30", "lo20", "lo10",
    "median", "hi10", "hi20", "hi30", "hi40", "hi50", "hi60", "hi70", "hi80", "hi90",
]
VALUE_COLUMNS = EXPECTED_HEADER[5:]


def load_generator():
    spec = importlib.util.spec_from_file_location("underreporting_generator", GENERATOR_PATH)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


def rounding_tolerance(quantity: str) -> float:
    return 0.0050000001 if quantity == "underreporting_factor" else 0.0005000001


def main() -> None:
    if len(sys.argv) != 2:
        raise SystemExit("usage: validate SCRIPT_AUDIT_JSON")
    audit_path = Path(sys.argv[1]).resolve()
    audit = json.loads(audit_path.read_text(encoding="utf-8"))
    csv_path = ROOT / audit["csv_path"]
    generator = load_generator()

    with csv_path.open(newline="", encoding="utf-8") as stream:
        reader = csv.DictReader(stream)
        assert reader.fieldnames == EXPECTED_HEADER
        rows = list(reader)
    assert len(rows) == 6
    assert {(r["metric"], r["quantity"]) for r in rows} == {
        (metric, quantity)
        for metric in ("cases", "deaths")
        for quantity in ("reporting_rate", "underreporting_rate", "underreporting_factor")
    }
    assert all(r["forecast_date"] == "2026-11-17" for r in rows)
    assert all(r["anchor_date"] == audit["anchor_date"] for r in rows)
    assert all(r["country"] == "DRC" for r in rows)

    by_key = {(r["metric"], r["quantity"]): r for r in rows}
    for row in rows:
        values = [float(row[column]) for column in VALUE_COLUMNS]
        assert values == sorted(values)
        if row["quantity"] == "reporting_rate":
            assert all(0.0 < value <= 1.0 for value in values)
        elif row["quantity"] == "underreporting_rate":
            assert all(0.0 <= value < 1.0 for value in values)
        else:
            assert all(value >= 1.0 for value in values)

    # Recompute each unrounded cell from the named beta parameters, then check
    # the formatted CSV and exact decreasing-transform side swaps.
    for metric in ("cases", "deaths"):
        model = generator.model_parameters(metric)
        raw = {}
        for quantity in ("reporting_rate", "underreporting_rate", "underreporting_factor"):
            row = by_key[(metric, quantity)]
            raw[quantity] = {}
            for column, p in generator.COLUMN_PROBABILITIES.items():
                expected = generator.transformed_quantile(
                    quantity, p, model["alpha"], model["beta"]
                )
                raw[quantity][column] = expected
                assert abs(float(row[column]) - expected) <= rounding_tolerance(quantity)

        for column, p in generator.COLUMN_PROBABILITIES.items():
            complement_column = min(
                generator.COLUMN_PROBABILITIES,
                key=lambda name: abs(generator.COLUMN_PROBABILITIES[name] - (1.0 - p)),
            )
            report_complement = raw["reporting_rate"][complement_column]
            assert math.isclose(
                raw["underreporting_rate"][column], 1.0 - report_complement,
                rel_tol=0.0, abs_tol=2e-14,
            )
            assert math.isclose(
                raw["underreporting_factor"][column], 1.0 / report_complement,
                rel_tol=0.0, abs_tol=2e-13,
            )

    result = {
        "status": "PASS",
        "csv": audit["csv_path"],
        "rows": len(rows),
        "header_exact": True,
        "domains": True,
        "ordering": True,
        "transforms_all_bounds": True,
        "formatted_cells_recomputed": 6 * 19,
    }
    validation_path = audit_path.with_name(audit_path.stem.replace("-audit", "-validation") + ".json")
    validation_path.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))
    print(validation_path.relative_to(ROOT))


if __name__ == "__main__":
    main()
