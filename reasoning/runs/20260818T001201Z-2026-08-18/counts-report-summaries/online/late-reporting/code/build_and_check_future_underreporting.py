import csv
from collections import defaultdict
from pathlib import Path


path = Path("forecasts/future_underreporting/2026-08-18_full.csv")
header = [
    "forecast_date", "anchor_date", "current_week_ending", "country", "metric",
    "quantity", "horizon", "horizon_week_ending", "median", "lo50", "hi50",
    "lo90", "hi90",
]
with path.open(newline="") as f:
    reader = csv.DictReader(f)
    assert reader.fieldnames == header, reader.fieldnames
    rows = list(reader)

assert len(rows) == 36
groups = defaultdict(list)
for row in rows:
    groups[row["country"], row["metric"]].append(row)
    vals = [float(row[x]) for x in ("lo90", "lo50", "median", "hi50", "hi90")]
    assert all(0 <= v <= 1 for v in vals), row
    assert vals == sorted(vals), row

assert set(groups) == {("DRC", "cases"), ("DRC", "deaths"),
                       ("Uganda", "cases"), ("Uganda", "deaths")}
for key, group in groups.items():
    assert len(group) == 9, (key, len(group))
    lookup = {(r["quantity"], r["horizon"]): r for r in group}
    assert set(lookup) == {
        ("unreported_this_week", "0"),
        *( ("late_report_fraction", f"+{k}") for k in range(1, 5) ),
        *( ("still_unreported_fraction", f"+{k}") for k in range(1, 5) ),
    }
    missing = float(lookup["unreported_this_week", "0"]["median"])
    late = [float(lookup["late_report_fraction", f"+{k}"]["median"])
            for k in range(1, 5)]
    remaining = [float(lookup["still_unreported_fraction", f"+{k}"]["median"])
                 for k in range(1, 5)]
    assert abs(missing - sum(late) - remaining[-1]) <= 0.001, key
    for k in range(4):
        assert abs(remaining[k] - (missing - sum(late[:k + 1]))) <= 0.001, key
    assert remaining == sorted(remaining, reverse=True), key

print(f"validated {path}: {len(rows)} rows, {len(groups)} country-metric groups")
