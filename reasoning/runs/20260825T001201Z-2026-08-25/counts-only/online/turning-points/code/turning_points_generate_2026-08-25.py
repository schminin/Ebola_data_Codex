"""Generate and validate the 2026-08-25 counts-only turning-point forecast."""

from __future__ import annotations

import csv
from datetime import date
from pathlib import Path


FORECAST_DATE = date(2026, 8, 25)
HORIZONS = [date(2026, 8, 30), date(2026, 9, 6), date(2026, 9, 13), date(2026, 9, 20)]
ANCHORS = {
    ("DRC", "cases"): (date(2026, 8, 20), 5375),
    ("DRC", "deaths"): (date(2026, 8, 20), 2557),
    ("Uganda", "cases"): (date(2026, 7, 28), 20),
    ("Uganda", "deaths"): (date(2026, 7, 28), 2),
}

# Endpoint probabilities, ordered plateau / peak-decline / reacceleration.
# Each tuple is a calibrated judgment conditional on the frozen surveillance evidence.
CHANGE_COMPONENTS = {
    ("DRC", "cases"): [(0.17, 0.08, 0.18), (0.20, 0.13, 0.16),
                         (0.21, 0.17, 0.14), (0.19, 0.19, 0.13)],
    ("DRC", "deaths"): [(0.12, 0.08, 0.15), (0.16, 0.12, 0.14),
                          (0.17, 0.17, 0.12), (0.16, 0.21, 0.12)],
    ("Uganda", "cases"): [(0.02, 0.01, 0.08), (0.02, 0.02, 0.10),
                            (0.02, 0.02, 0.12), (0.02, 0.02, 0.11)],
    ("Uganda", "deaths"): [(0.01, 0.01, 0.04), (0.01, 0.01, 0.06),
                             (0.02, 0.01, 0.07), (0.02, 0.01, 0.07)],
}


def next_output_path() -> Path:
    base = Path("forecasts/turning_points/2026-08-25_full.csv")
    if not base.exists():
        return base
    version = 2
    while True:
        candidate = base.with_name(f"2026-08-25_full_v{version}.csv")
        if not candidate.exists():
            return candidate
        version += 1


def make_rows() -> list[dict[str, str]]:
    rows: list[dict[str, str]] = []
    for country, metric in ANCHORS:
        anchor_date, _anchor_value = ANCHORS[(country, metric)]
        for index, horizon_date in enumerate(HORIZONS, start=1):
            plateau, peak_decline, reacceleration = CHANGE_COMPONENTS[(country, metric)][index - 1]
            any_change = round(plateau + peak_decline + reacceleration, 2)
            values = {
                "continued_trend": round(1 - any_change, 2),
                "any_substantial_change": any_change,
                "plateau": plateau,
                "peak_decline": peak_decline,
                "reacceleration": reacceleration,
            }
            for event in ("continued_trend", "any_substantial_change", "plateau", "peak_decline", "reacceleration"):
                rows.append({
                    "forecast_date": FORECAST_DATE.isoformat(),
                    "anchor_date": anchor_date.isoformat(),
                    "days_from_anchor": str((horizon_date - anchor_date).days),
                    "country": country,
                    "metric": metric,
                    "event": event,
                    "horizon": f"+{index}",
                    "horizon_date": horizon_date.isoformat(),
                    "probability": f"{values[event]:.2f}",
                })
    return rows


def validate(rows: list[dict[str, str]]) -> None:
    assert len(rows) == 80
    expected_header = ["forecast_date", "anchor_date", "days_from_anchor", "country", "metric", "event", "horizon", "horizon_date", "probability"]
    assert list(rows[0]) == expected_header
    cells: dict[tuple[str, str, str], dict[str, float]] = {}
    for row in rows:
        probability = float(row["probability"])
        assert 0 < probability < 1
        cells.setdefault((row["country"], row["metric"], row["horizon"]), {})[row["event"]] = probability
    assert len(cells) == 16
    for events in cells.values():
        assert set(events) == {"continued_trend", "any_substantial_change", "plateau", "peak_decline", "reacceleration"}
        assert abs(events["continued_trend"] + events["any_substantial_change"] - 1) <= 0.01
        assert abs(events["any_substantial_change"] - events["plateau"] - events["peak_decline"] - events["reacceleration"]) <= 0.01
    for country in ("DRC", "Uganda"):
        for horizon in ("+1", "+2", "+3", "+4"):
            assert cells[(country, "deaths", horizon)]["any_substantial_change"] <= cells[(country, "cases", horizon)]["any_substantial_change"]


def main() -> None:
    rows = make_rows()
    validate(rows)
    output = next_output_path()
    with output.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print(output)


if __name__ == "__main__":
    main()
