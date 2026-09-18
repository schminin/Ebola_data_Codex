import csv
import sys
from collections import defaultdict

path = sys.argv[1]
with open(path, newline="") as stream:
    rows = list(csv.DictReader(stream))

expected = [
    "forecast_date", "anchor_date", "current_week_ending", "country", "metric",
    "quantity", "horizon", "horizon_week_ending", "median", "lo50", "hi50",
    "lo90", "hi90",
]
if list(rows[0]) != expected:
    raise SystemExit("unexpected header")
groups = defaultdict(list)
for row in rows:
    values = [float(row[k]) for k in ("lo90", "lo50", "median", "hi50", "hi90")]
    if not (all(0 <= v <= 1 for v in values) and values == sorted(values)):
        raise SystemExit(f"invalid interval: {row}")
    groups[(row["country"], row["metric"])].append(row)
for key, group in groups.items():
    if len(group) != 9:
        raise SystemExit(f"wrong row count for {key}")
    median = { (r["quantity"], r["horizon"]): float(r["median"]) for r in group }
    unreported = median[("unreported_this_week", "0")]
    late = [median[("late_report_fraction", f"+{k}")] for k in range(1, 5)]
    still = [median[("still_unreported_fraction", f"+{k}")] for k in range(1, 5)]
    if abs(unreported - sum(late) - still[-1]) > 0.0005:
        raise SystemExit(f"coherence failure: {key}")
    for k in range(4):
        if abs(still[k] - (unreported - sum(late[: k + 1]))) > 0.0005:
            raise SystemExit(f"remaining-share failure: {key}, +{k + 1}")
    if still != sorted(still, reverse=True):
        raise SystemExit(f"non-monotone remaining-share sequence: {key}")
if len(rows) != 36 or set(c for c, _ in groups) != {"DRC", "Uganda"}:
    raise SystemExit("wrong overall scope")
print(f"PASS: {len(rows)} rows; {len(groups)} country-metric groups")
