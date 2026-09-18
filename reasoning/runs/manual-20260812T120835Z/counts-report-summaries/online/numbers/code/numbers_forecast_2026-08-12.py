"""Write and validate the 2026-08-12 reported-count forecast artifact.

All quantile paths are specified for weekly reported increments.  Cumulative
quantiles are constructed by adding the same quantile's prior increments to
the country-specific observed anchor, preserving the required arithmetic.
"""

from __future__ import annotations

import csv
from collections import defaultdict
from datetime import date
from pathlib import Path


FORECAST_DATE = "2026-08-12"
OUT = Path("forecasts/numbers/2026-08-12_full.csv")
FIELDS = [
    "forecast_date", "anchor_date", "days_from_anchor", "country", "metric",
    "type", "horizon", "horizon_date", "median", "lo50", "hi50", "lo90", "hi90",
]

# Each tuple is median, q25, q75, q05, q95 for the *weekly reported increment*.
SPECS = {
    ("DRC", "cases"): {
        "anchor_date": "2026-08-10", "anchor": 4449,
        "weeks": [("+1", "2026-08-16", 6, (550, 440, 670, 290, 920)),
                  ("+2", "2026-08-23", 13, (565, 430, 720, 270, 1000)),
                  ("+3", "2026-08-30", 20, (580, 420, 770, 250, 1100)),
                  ("+4", "2026-09-06", 27, (600, 410, 830, 240, 1220))],
    },
    ("DRC", "deaths"): {
        "anchor_date": "2026-08-10", "anchor": 2061,
        "weeks": [("+1", "2026-08-16", 6, (300, 240, 370, 140, 500)),
                  ("+2", "2026-08-23", 13, (310, 230, 400, 130, 550)),
                  ("+3", "2026-08-30", 20, (320, 220, 430, 120, 610)),
                  ("+4", "2026-09-06", 27, (330, 210, 465, 110, 675))],
    },
    ("Uganda", "cases"): {
        "anchor_date": "2026-07-28", "anchor": 20,
        "weeks": [("+1", "2026-08-16", 19, (0, 0, 1, 0, 5)),
                  ("+2", "2026-08-23", 26, (0, 0, 1, 0, 6)),
                  ("+3", "2026-08-30", 33, (0, 0, 1, 0, 8)),
                  ("+4", "2026-09-06", 40, (0, 0, 2, 0, 10))],
    },
    ("Uganda", "deaths"): {
        "anchor_date": "2026-07-28", "anchor": 2,
        "weeks": [("+1", "2026-08-16", 19, (0, 0, 0, 0, 1)),
                  ("+2", "2026-08-23", 26, (0, 0, 0, 0, 1)),
                  ("+3", "2026-08-30", 33, (0, 0, 1, 0, 2)),
                  ("+4", "2026-09-06", 40, (0, 0, 1, 0, 3))],
    },
}


def row(country, metric, kind, horizon, horizon_date, days, values, anchor_date):
    med, lo50, hi50, lo90, hi90 = values
    return dict(zip(FIELDS, [FORECAST_DATE, anchor_date, days, country, metric, kind,
                             horizon, horizon_date, med, lo50, hi50, lo90, hi90]))


rows = []
for (country, metric), spec in SPECS.items():
    running = [0, 0, 0, 0, 0]
    cumulative_rows = []
    for horizon, horizon_date, days, weekly in spec["weeks"]:
        rows.append(row(country, metric, "new", horizon, horizon_date, days, weekly,
                        spec["anchor_date"]))
        running = [a + b for a, b in zip(running, weekly)]
        cumulative = tuple(spec["anchor"] + value for value in running)
        cumulative_rows.append(row(country, metric, "cumulative", horizon, horizon_date,
                                   days, cumulative, spec["anchor_date"]))
    rows.extend(cumulative_rows)

# Structural checks required by the task.
assert len(rows) == 32
assert list(rows[0]) == FIELDS
by_key = defaultdict(list)
for item in rows:
    vals = [int(item[k]) for k in ("lo90", "lo50", "median", "hi50", "hi90")]
    assert all(v >= 0 for v in vals) and vals == sorted(vals), item
    by_key[(item["country"], item["metric"], item["type"])].append(item)
for (country, metric, kind), group in by_key.items():
    assert len(group) == 4
    if kind == "cumulative":
        anchor = SPECS[(country, metric)]["anchor"]
        assert all(int(x["median"]) >= anchor for x in group)
        # Cumulative interval widths never shrink with horizon.
        widths = [int(x["hi90"]) - int(x["lo90"]) for x in group]
        assert widths == sorted(widths), (country, metric, widths)
        new_group = by_key[(country, metric, "new")]
        running = [0, 0, 0, 0, 0]
        for cumulative, new in zip(group, new_group):
            weekly = [int(new[k]) for k in ("median", "lo50", "hi50", "lo90", "hi90")]
            running = [a + b for a, b in zip(running, weekly)]
            expected = [anchor + x for x in running]
            actual = [int(cumulative[k]) for k in ("median", "lo50", "hi50", "lo90", "hi90")]
            assert actual == expected, (cumulative, expected)

OUT.parent.mkdir(parents=True, exist_ok=True)
with OUT.open("w", newline="") as handle:
    writer = csv.DictWriter(handle, fieldnames=FIELDS)
    writer.writeheader()
    writer.writerows(rows)

print(f"wrote {OUT} with {len(rows)} rows")
