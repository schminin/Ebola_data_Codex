from __future__ import annotations

import csv
from datetime import date
from pathlib import Path

OUT = Path("forecasts/numbers/2026-09-15_full.csv")
HEAD = [
    "forecast_date", "anchor_date", "days_from_anchor", "country", "metric",
    "type", "horizon", "horizon_date", "median", "lo50", "hi50", "lo90", "hi90",
]

# Quantiles are ordered median, 25th, 75th, 5th, 95th.  Cumulative values
# are derived only by summing the corresponding weekly-new quantile path.
spec = {
    "DRC": {
        "anchor_date": date(2026, 9, 12),
        "anchors": {"cases": 7200, "deaths": 3475},
        "new": {
            "cases": [(600, 500, 725, 350, 1000), (615, 450, 825, 275, 1250),
                      (630, 400, 950, 225, 1550), (645, 350, 1100, 150, 1900)],
            "deaths": [(300, 245, 365, 175, 510), (308, 230, 400, 140, 625),
                       (316, 215, 440, 115, 775), (324, 200, 490, 90, 950)],
        },
    },
    "Uganda": {
        "anchor_date": date(2026, 7, 28),
        "anchors": {"cases": 20, "deaths": 2},
        "new": {
            "cases": [(0, 0, 3, 0, 7), (0, 0, 5, 0, 12),
                      (0, 0, 8, 0, 20), (0, 0, 11, 0, 36)],
            "deaths": [(0, 0, 1, 0, 2), (0, 0, 2, 0, 3),
                       (0, 0, 2, 0, 5), (0, 0, 3, 0, 7)],
        },
    },
}

forecast_date = date(2026, 9, 15)
horizon_dates = [date(2026, 9, 20), date(2026, 9, 27), date(2026, 10, 4), date(2026, 10, 11)]
rows = []
for country, country_spec in spec.items():
    anchor_date = country_spec["anchor_date"]
    for metric in ("cases", "deaths"):
        new_paths = country_spec["new"][metric]
        running = [country_spec["anchors"][metric]] * 5
        for i, (horizon_date, values) in enumerate(zip(horizon_dates, new_paths), start=1):
            days = (horizon_date - anchor_date).days
            rows.append([forecast_date.isoformat(), anchor_date.isoformat(), days, country, metric,
                         "new", f"+{i}", horizon_date.isoformat(), *values])
        for i, (horizon_date, values) in enumerate(zip(horizon_dates, new_paths), start=1):
            running = [a + b for a, b in zip(running, values)]
            days = (horizon_date - anchor_date).days
            rows.append([forecast_date.isoformat(), anchor_date.isoformat(), days, country, metric,
                         "cumulative", f"+{i}", horizon_date.isoformat(), *running])

with OUT.open("w", newline="") as f:
    writer = csv.writer(f, lineterminator="\n")
    writer.writerow(HEAD)
    writer.writerows(rows)

print(OUT)
