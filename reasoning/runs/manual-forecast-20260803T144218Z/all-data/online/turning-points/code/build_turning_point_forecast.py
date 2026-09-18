"""Build and validate the 2026-08-03 endpoint-regime forecast CSV.

The probabilities are judgemental, evidence-conditioned endpoint probabilities.
This script makes the machine-readable output and enforces the delivery contract.
"""
from __future__ import annotations

import csv
from collections import Counter
from datetime import date
from pathlib import Path


ROOT = Path("/work")
OUT_DIR = ROOT / "forecasts" / "turning_points"
FORECAST_DATE = date.fromisoformat("2026-08-03")
HORIZONS = {
    "+1": date.fromisoformat("2026-08-09"),
    "+2": date.fromisoformat("2026-08-16"),
    "+3": date.fromisoformat("2026-08-23"),
    "+4": date.fromisoformat("2026-08-30"),
}
ANCHORS = {
    "DRC": date.fromisoformat("2026-08-01"),
    "Uganda": date.fromisoformat("2026-07-28"),
}

# Values are (plateau, peak_decline, reacceleration).  continued_trend is
# residual; any_substantial_change is their sum.  They are intentionally not
# constrained to be monotone, because each endpoint is a separate snapshot.
REGIMES = {
    "DRC": {
        "cases": {
            "+1": (0.18, 0.09, 0.15),
            "+2": (0.22, 0.12, 0.13),
            "+3": (0.24, 0.15, 0.10),
            "+4": (0.22, 0.17, 0.08),
        },
        "deaths": {
            "+1": (0.14, 0.06, 0.14),
            "+2": (0.18, 0.09, 0.13),
            "+3": (0.20, 0.13, 0.12),
            "+4": (0.21, 0.15, 0.08),
        },
    },
    "Uganda": {
        "cases": {
            "+1": (0.02, 0.01, 0.04),
            "+2": (0.03, 0.01, 0.05),
            "+3": (0.03, 0.01, 0.06),
            "+4": (0.03, 0.02, 0.06),
        },
        "deaths": {
            "+1": (0.01, 0.01, 0.02),
            "+2": (0.02, 0.01, 0.02),
            "+3": (0.02, 0.01, 0.03),
            "+4": (0.02, 0.02, 0.03),
        },
    },
}
HEADER = [
    "forecast_date", "anchor_date", "days_from_anchor", "country", "metric",
    "event", "horizon", "horizon_date", "probability",
]


def choose_path() -> Path:
    candidate = OUT_DIR / f"{FORECAST_DATE}_full.csv"
    if not candidate.exists():
        return candidate
    version = 2
    while True:
        candidate = OUT_DIR / f"{FORECAST_DATE}_full_v{version}.csv"
        if not candidate.exists():
            return candidate
        version += 1


def build_rows() -> list[dict[str, str]]:
    rows = []
    for country, metrics in REGIMES.items():
        anchor = ANCHORS[country]
        for metric, horizons in metrics.items():
            for horizon, (plateau, peak, reacceleration) in horizons.items():
                changed = round(plateau + peak + reacceleration, 2)
                events = {
                    "continued_trend": round(1 - changed, 2),
                    "any_substantial_change": changed,
                    "plateau": plateau,
                    "peak_decline": peak,
                    "reacceleration": reacceleration,
                }
                for event, probability in events.items():
                    rows.append({
                        "forecast_date": str(FORECAST_DATE),
                        "anchor_date": str(anchor),
                        "days_from_anchor": str((HORIZONS[horizon] - anchor).days),
                        "country": country,
                        "metric": metric,
                        "event": event,
                        "horizon": horizon,
                        "horizon_date": str(HORIZONS[horizon]),
                        "probability": f"{probability:.2f}",
                    })
    return rows


def validate(rows: list[dict[str, str]]) -> None:
    assert len(rows) == 80
    assert Counter(row["country"] for row in rows) == {"DRC": 40, "Uganda": 40}
    assert all(list(row) == HEADER for row in rows)
    grouped: dict[tuple[str, str, str], dict[str, float]] = {}
    for row in rows:
        value = float(row["probability"])
        assert 0 <= value <= 1
        grouped.setdefault((row["country"], row["metric"], row["horizon"]), {})[row["event"]] = value
    assert len(grouped) == 16
    for events in grouped.values():
        assert set(events) == {
            "continued_trend", "any_substantial_change", "plateau", "peak_decline", "reacceleration"
        }
        assert abs(events["continued_trend"] + events["any_substantial_change"] - 1) <= 0.01
        assert abs(events["any_substantial_change"] - events["plateau"] - events["peak_decline"] - events["reacceleration"]) <= 0.01
    for country in ANCHORS:
        for horizon in HORIZONS:
            deaths = grouped[(country, "deaths", horizon)]["any_substantial_change"]
            cases = grouped[(country, "cases", horizon)]["any_substantial_change"]
            assert deaths <= cases + 1e-9


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    rows = build_rows()
    validate(rows)
    output = choose_path()
    with output.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=HEADER)
        writer.writeheader()
        writer.writerows(rows)
    print(output)
    print("validation: 80 rows; 40/country; identities, range, and death<=case checks passed")


if __name__ == "__main__":
    main()
