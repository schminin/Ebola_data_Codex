"""Generate and validate the 2026-09-08 turning-point forecast artifact."""
from __future__ import annotations

import csv
from collections import defaultdict
from datetime import date
from pathlib import Path

ROOT = Path("/work")
OUT = ROOT / "forecasts/turning_points/2026-09-08_full.csv"
FORECAST_DATE = "2026-09-08"

# Components are (plateau, peak_decline, reacceleration).  The aggregate and
# continued-trend values are derived, so the identities cannot drift.
SPEC = {
    ("DRC", "cases"): {
        "anchor_date": "2026-09-05", "anchor": 6604,
        "+1": ("2026-09-13", (0.15, 0.06, 0.11)),
        "+2": ("2026-09-20", (0.21, 0.11, 0.10)),
        "+3": ("2026-09-27", (0.26, 0.16, 0.08)),
        "+4": ("2026-10-04", (0.28, 0.20, 0.06)),
    },
    ("DRC", "deaths"): {
        "anchor_date": "2026-09-05", "anchor": 3175,
        "+1": ("2026-09-13", (0.12, 0.06, 0.07)),
        "+2": ("2026-09-20", (0.18, 0.10, 0.06)),
        "+3": ("2026-09-27", (0.23, 0.15, 0.05)),
        "+4": ("2026-10-04", (0.25, 0.19, 0.04)),
    },
    ("Uganda", "cases"): {
        "anchor_date": "2026-07-28", "anchor": 20,
        "+1": ("2026-09-13", (0.02, 0.01, 0.13)),
        "+2": ("2026-09-20", (0.03, 0.01, 0.14)),
        "+3": ("2026-09-27", (0.03, 0.01, 0.16)),
        "+4": ("2026-10-04", (0.03, 0.01, 0.14)),
    },
    ("Uganda", "deaths"): {
        "anchor_date": "2026-07-28", "anchor": 2,
        "+1": ("2026-09-13", (0.02, 0.01, 0.06)),
        "+2": ("2026-09-20", (0.03, 0.01, 0.08)),
        "+3": ("2026-09-27", (0.03, 0.01, 0.10)),
        "+4": ("2026-10-04", (0.03, 0.01, 0.08)),
    },
}

EVENT_ORDER = ["continued_trend", "any_substantial_change", "plateau", "peak_decline", "reacceleration"]
rows = []
for (country, metric), item in SPEC.items():
    anchor_date = date.fromisoformat(item["anchor_date"])
    for horizon in ("+1", "+2", "+3", "+4"):
        horizon_date, (plateau, peak_decline, reacceleration) = item[horizon]
        change = round(plateau + peak_decline + reacceleration, 2)
        values = {
            "continued_trend": round(1 - change, 2),
            "any_substantial_change": change,
            "plateau": plateau,
            "peak_decline": peak_decline,
            "reacceleration": reacceleration,
        }
        lead = (date.fromisoformat(horizon_date) - anchor_date).days
        for event in EVENT_ORDER:
            rows.append({
                "forecast_date": FORECAST_DATE,
                "anchor_date": item["anchor_date"],
                "days_from_anchor": lead,
                "country": country,
                "metric": metric,
                "event": event,
                "horizon": horizon,
                "horizon_date": horizon_date,
                "probability": f"{values[event]:.2f}",
            })

assert len(rows) == 80
by_key = defaultdict(dict)
for row in rows:
    probability = float(row["probability"])
    assert 0 <= probability <= 1
    by_key[(row["country"], row["metric"], row["horizon"])][row["event"]] = probability
for events in by_key.values():
    assert set(events) == set(EVENT_ORDER)
    assert abs(events["continued_trend"] + events["any_substantial_change"] - 1) <= 0.01
    assert abs(events["any_substantial_change"] - events["plateau"] - events["peak_decline"] - events["reacceleration"]) <= 0.01
for country in ("DRC", "Uganda"):
    for horizon in ("+1", "+2", "+3", "+4"):
        assert by_key[(country, "deaths", horizon)]["any_substantial_change"] <= by_key[(country, "cases", horizon)]["any_substantial_change"]

OUT.parent.mkdir(parents=True, exist_ok=True)
with OUT.open("w", newline="") as handle:
    writer = csv.DictWriter(handle, fieldnames=["forecast_date", "anchor_date", "days_from_anchor", "country", "metric", "event", "horizon", "horizon_date", "probability"])
    writer.writeheader()
    writer.writerows(rows)

print(f"wrote {OUT} ({len(rows)} rows); all checks passed")
