from __future__ import annotations

import csv
from collections import defaultdict
from datetime import date
from pathlib import Path

FORECAST_DATE = "2026-09-01"
OUT = Path("forecasts/turning_points/2026-09-01_full.csv")
EVENTS = [
    "continued_trend",
    "any_substantial_change",
    "plateau",
    "peak_decline",
    "reacceleration",
]

# Change components are elicited endpoint probabilities.  They describe the
# reported-curve regime at the dated horizon, not the chance of a change at
# any time before it.
SPEC = {
    ("DRC", "cases"): {
        "anchor": "2026-08-28",
        "horizons": [("+1", "2026-09-06"), ("+2", "2026-09-13"),
                     ("+3", "2026-09-20"), ("+4", "2026-09-27")],
        "components": [(0.22, 0.10, 0.18), (0.25, 0.17, 0.13),
                       (0.26, 0.22, 0.10), (0.25, 0.21, 0.10)],
    },
    ("DRC", "deaths"): {
        "anchor": "2026-08-28",
        "horizons": [("+1", "2026-09-06"), ("+2", "2026-09-13"),
                     ("+3", "2026-09-20"), ("+4", "2026-09-27")],
        "components": [(0.15, 0.11, 0.16), (0.20, 0.16, 0.12),
                       (0.22, 0.22, 0.09), (0.21, 0.23, 0.08)],
    },
    ("Uganda", "cases"): {
        "anchor": "2026-07-28",
        "horizons": [("+1", "2026-09-06"), ("+2", "2026-09-13"),
                     ("+3", "2026-09-20"), ("+4", "2026-09-27")],
        "components": [(0.02, 0.01, 0.11), (0.03, 0.02, 0.12),
                       (0.03, 0.02, 0.13), (0.03, 0.02, 0.12)],
    },
    ("Uganda", "deaths"): {
        "anchor": "2026-07-28",
        "horizons": [("+1", "2026-09-06"), ("+2", "2026-09-13"),
                     ("+3", "2026-09-20"), ("+4", "2026-09-27")],
        "components": [(0.01, 0.01, 0.06), (0.01, 0.01, 0.09),
                       (0.02, 0.01, 0.09), (0.02, 0.01, 0.08)],
    },
}


def main() -> None:
    rows: list[dict[str, str]] = []
    for (country, metric), spec in SPEC.items():
        anchor = date.fromisoformat(spec["anchor"])
        for (horizon, horizon_date), (plateau, peak, reaccel) in zip(
            spec["horizons"], spec["components"], strict=True
        ):
            change = round(plateau + peak + reaccel, 2)
            probabilities = {
                "continued_trend": round(1 - change, 2),
                "any_substantial_change": change,
                "plateau": plateau,
                "peak_decline": peak,
                "reacceleration": reaccel,
            }
            lead = (date.fromisoformat(horizon_date) - anchor).days
            for event in EVENTS:
                rows.append(
                    {
                        "forecast_date": FORECAST_DATE,
                        "anchor_date": spec["anchor"],
                        "days_from_anchor": str(lead),
                        "country": country,
                        "metric": metric,
                        "event": event,
                        "horizon": horizon,
                        "horizon_date": horizon_date,
                        "probability": f"{probabilities[event]:.2f}",
                    }
                )

    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=[
            "forecast_date", "anchor_date", "days_from_anchor", "country",
            "metric", "event", "horizon", "horizon_date", "probability",
        ])
        writer.writeheader()
        writer.writerows(rows)

    assert len(rows) == 80
    grouped: dict[tuple[str, str, str], dict[str, float]] = defaultdict(dict)
    for row in rows:
        grouped[(row["country"], row["metric"], row["horizon"])][row["event"]] = float(row["probability"])
    assert len(grouped) == 16
    for key, p in grouped.items():
        assert set(p) == set(EVENTS), key
        assert all(0 <= value <= 1 for value in p.values()), key
        assert abs(p["continued_trend"] + p["any_substantial_change"] - 1) <= 0.01, key
        assert abs(p["plateau"] + p["peak_decline"] + p["reacceleration"] - p["any_substantial_change"]) <= 0.01, key
    for horizon in ("+1", "+2", "+3", "+4"):
        for country in ("DRC", "Uganda"):
            assert grouped[(country, "deaths", horizon)]["any_substantial_change"] <= grouped[(country, "cases", horizon)]["any_substantial_change"]
    print(f"wrote {OUT} ({len(rows)} rows; all checks passed)")


if __name__ == "__main__":
    main()
