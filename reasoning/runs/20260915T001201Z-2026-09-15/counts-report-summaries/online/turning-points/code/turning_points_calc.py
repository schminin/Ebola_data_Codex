"""Create and validate the 2026-09-15 turning-point forecast CSV.

This is a transparent formatter/validator: it does not fit or project case counts.
The probability vectors were elicited from the documented, population-level
surveillance assessment in reasoning/2026-09-15_turning-point-forecast-full.md.
"""

import csv
from datetime import date
from pathlib import Path


FORECAST_DATE = "2026-09-15"
HORIZONS = [
    ("+1", "2026-09-20"),
    ("+2", "2026-09-27"),
    ("+3", "2026-10-04"),
    ("+4", "2026-10-11"),
]
ANCHORS = {
    ("DRC", "cases"): "2026-09-12",
    ("DRC", "deaths"): "2026-09-12",
    ("Uganda", "cases"): "2026-07-28",
    ("Uganda", "deaths"): "2026-07-28",
}
# Values are (continued_trend, plateau, peak_decline, reacceleration).
VECTORS = {
    ("DRC", "cases"): [
        (0.59, 0.14, 0.11, 0.16),
        (0.53, 0.16, 0.14, 0.17),
        (0.48, 0.18, 0.17, 0.17),
        (0.45, 0.20, 0.19, 0.16),
    ],
    ("DRC", "deaths"): [
        (0.70, 0.10, 0.09, 0.11),
        (0.64, 0.12, 0.11, 0.13),
        (0.59, 0.14, 0.13, 0.14),
        (0.55, 0.16, 0.15, 0.14),
    ],
    ("Uganda", "cases"): [
        (0.82, 0.02, 0.01, 0.15),
        (0.79, 0.03, 0.01, 0.17),
        (0.75, 0.03, 0.02, 0.20),
        (0.72, 0.04, 0.02, 0.22),
    ],
    ("Uganda", "deaths"): [
        (0.91, 0.02, 0.01, 0.06),
        (0.89, 0.02, 0.01, 0.08),
        (0.87, 0.03, 0.01, 0.09),
        (0.84, 0.03, 0.02, 0.11),
    ],
}


def main() -> None:
    rows = []
    for key, vectors in VECTORS.items():
        country, metric = key
        anchor = date.fromisoformat(ANCHORS[key])
        for (horizon, horizon_date), vector in zip(HORIZONS, vectors):
            continued, plateau, peak_decline, reacceleration = vector
            any_change = round(plateau + peak_decline + reacceleration, 2)
            values = {
                "continued_trend": continued,
                "any_substantial_change": any_change,
                "plateau": plateau,
                "peak_decline": peak_decline,
                "reacceleration": reacceleration,
            }
            assert abs(continued + any_change - 1) <= 0.01
            assert abs(any_change - plateau - peak_decline - reacceleration) <= 0.01
            for event, probability in values.items():
                assert 0 <= probability <= 1
                rows.append({
                    "forecast_date": FORECAST_DATE,
                    "anchor_date": anchor.isoformat(),
                    "days_from_anchor": (date.fromisoformat(horizon_date) - anchor).days,
                    "country": country,
                    "metric": metric,
                    "event": event,
                    "horizon": horizon,
                    "horizon_date": horizon_date,
                    "probability": f"{probability:.2f}",
                })

    for country in ("DRC", "Uganda"):
        assert sum(row["country"] == country for row in rows) == 40
        for horizon in range(4):
            case_change = VECTORS[(country, "cases")][horizon]
            death_change = VECTORS[(country, "deaths")][horizon]
            assert sum(death_change[1:]) <= sum(case_change[1:]) + 1e-9

    output = Path("forecasts/turning_points/2026-09-15_full.csv")
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=[
            "forecast_date", "anchor_date", "days_from_anchor", "country",
            "metric", "event", "horizon", "horizon_date", "probability",
        ])
        writer.writeheader()
        writer.writerows(rows)
    print(f"validated {len(rows)} rows and wrote {output}")


if __name__ == "__main__":
    main()
