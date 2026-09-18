#!/usr/bin/env python3
"""Generate the 2026-08-18 reported-count forecast and run local checks."""
from __future__ import annotations

import csv
from datetime import date
from pathlib import Path


FORECAST_DATE = "2026-08-18"
OUT = Path("forecasts/numbers/2026-08-18_full.csv")
FIELDS = [
    "forecast_date", "anchor_date", "days_from_anchor", "country", "metric",
    "type", "horizon", "horizon_date", "median", "lo50", "hi50", "lo90", "hi90",
]

# Each tuple is median, lower 50%, upper 50%, lower 90%, upper 90% for weekly new reports.
NEW = {
    ("DRC", "cases"): ([700, 720, 740, 760], [520, 500, 480, 460], [900, 1020, 1150, 1280], [320, 280, 250, 220], [1250, 1500, 1800, 2150]),
    ("DRC", "deaths"): ([400, 410, 420, 430], [300, 290, 280, 270], [510, 570, 640, 710], [190, 170, 150, 130], [680, 820, 980, 1160]),
    ("Uganda", "cases"): ([0, 0, 0, 0], [0, 0, 0, 0], [1, 2, 3, 4], [0, 0, 0, 0], [6, 9, 13, 18]),
    ("Uganda", "deaths"): ([0, 0, 0, 0], [0, 0, 0, 0], [0, 1, 1, 2], [0, 0, 0, 0], [1, 2, 3, 5]),
}
ANCHORS = {
    ("DRC", "cases"): ("2026-08-11", 4566),
    ("DRC", "deaths"): ("2026-08-11", 2128),
    ("Uganda", "cases"): ("2026-07-28", 20),
    ("Uganda", "deaths"): ("2026-07-28", 2),
}
HORIZON_DATES = ["2026-08-23", "2026-08-30", "2026-09-06", "2026-09-13"]


def main() -> None:
    rows = []
    for country in ("DRC", "Uganda"):
        for metric in ("cases", "deaths"):
            anchor_date, anchor = ANCHORS[(country, metric)]
            quantiles = NEW[(country, metric)]
            cumulative = [anchor] * 5
            for hdate_i, hdate in enumerate(HORIZON_DATES):
                vals = [q[hdate_i] for q in quantiles]
                rows.append({
                    "forecast_date": FORECAST_DATE,
                    "anchor_date": anchor_date,
                    "days_from_anchor": (date.fromisoformat(hdate) - date.fromisoformat(anchor_date)).days,
                    "country": country, "metric": metric, "type": "new",
                    "horizon": f"+{hdate_i + 1}", "horizon_date": hdate,
                    "median": vals[0], "lo50": vals[1], "hi50": vals[2], "lo90": vals[3], "hi90": vals[4],
                })
                for j, value in enumerate(vals):
                    cumulative[j] += value
                rows.append({
                    "forecast_date": FORECAST_DATE,
                    "anchor_date": anchor_date,
                    "days_from_anchor": (date.fromisoformat(hdate) - date.fromisoformat(anchor_date)).days,
                    "country": country, "metric": metric, "type": "cumulative",
                    "horizon": f"+{hdate_i + 1}", "horizon_date": hdate,
                    "median": cumulative[0], "lo50": cumulative[1], "hi50": cumulative[2], "lo90": cumulative[3], "hi90": cumulative[4],
                })

    # Contract checks: row count, integer/ordered quantiles, and accumulation identity.
    assert len(rows) == 32
    for row in rows:
        vals = [int(row[x]) for x in ("lo90", "lo50", "median", "hi50", "hi90")]
        assert vals == sorted(vals) and vals[0] >= 0, row
    for country in ("DRC", "Uganda"):
        for metric in ("cases", "deaths"):
            anchor = ANCHORS[(country, metric)][1]
            new_rows = [r for r in rows if (r["country"], r["metric"], r["type"]) == (country, metric, "new")]
            cum_rows = [r for r in rows if (r["country"], r["metric"], r["type"]) == (country, metric, "cumulative")]
            for q in ("median", "lo50", "hi50", "lo90", "hi90"):
                total = anchor
                previous_width = -1
                for nr, cr in zip(new_rows, cum_rows):
                    total += int(nr[q])
                    assert int(cr[q]) == total
                    assert int(cr[q]) >= anchor
                    width = int(cr["hi90"]) - int(cr["lo90"])
                    assert width >= previous_width
                    previous_width = width

    with OUT.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    main()
