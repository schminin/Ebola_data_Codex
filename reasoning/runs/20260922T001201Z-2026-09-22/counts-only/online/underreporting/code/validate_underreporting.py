"""Validate the rounded present-state underreporting CSV."""
import csv
import math
import sys

PATH = sys.argv[1]
EXPECTED_HEADER = [
    "forecast_date", "anchor_date", "country", "metric", "quantity",
    "median", "lo50", "hi50", "lo90", "hi90",
]

with open(PATH, newline="") as handle:
    reader = csv.DictReader(handle)
    assert reader.fieldnames == EXPECTED_HEADER, reader.fieldnames
    rows = list(reader)

assert len(rows) == 12, len(rows)
groups = {}
for row in rows:
    assert row["metric"] in {"cases", "deaths"}
    assert row["quantity"] in {
        "reporting_rate", "underreporting_rate", "underreporting_factor"
    }
    values = {key: float(row[key]) for key in ("median", "lo50", "hi50", "lo90", "hi90")}
    assert values["lo90"] <= values["lo50"] <= values["median"] <= values["hi50"] <= values["hi90"]
    if row["quantity"] == "reporting_rate":
        assert all(0 < value <= 1 for value in values.values())
    elif row["quantity"] == "underreporting_rate":
        assert all(0 <= value < 1 for value in values.values())
    else:
        assert all(value >= 1 for value in values.values())
    groups.setdefault((row["country"], row["metric"]), {})[row["quantity"]] = values

assert set(groups) == {("DRC", "cases"), ("DRC", "deaths"), ("Uganda", "cases"), ("Uganda", "deaths")}
for values in groups.values():
    assert set(values) == {"reporting_rate", "underreporting_rate", "underreporting_factor"}
    r, u, f = values["reporting_rate"], values["underreporting_rate"], values["underreporting_factor"]
    # The factor and underreporting distributions reverse the reporting-rate bounds.
    for r_key, u_key, f_key in (
        ("median", "median", "median"), ("hi50", "lo50", "lo50"),
        ("lo50", "hi50", "hi50"), ("hi90", "lo90", "lo90"),
        ("lo90", "hi90", "hi90"),
    ):
        assert abs(u[u_key] - (1 - r[r_key])) <= 0.0011
        assert abs(f[f_key] - (1 / r[r_key])) <= 0.011

print(f"validated {len(rows)} rows and {len(groups)} country-metric groups")
