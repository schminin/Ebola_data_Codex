#!/usr/bin/env python3
"""Generate and validate the 2026-08-03 recoverable reporting-delay nowcast."""

from __future__ import annotations

import csv
from pathlib import Path


ROOT = Path("/work")
FORECAST_DATE = "2026-08-03"
CURRENT_WEEK = "2026-08-02"
HORIZON_DATES = {0: CURRENT_WEEK, 1: "2026-08-09", 2: "2026-08-16", 3: "2026-08-23", 4: "2026-08-30"}
QUANTILES = ("lo90", "lo50", "median", "hi50", "hi90")

# Each scenario is (unreported in cohort's own week, late +1, late +2,
# late +3, late +4, residual still missing after +4).  The five scenarios
# are deliberately coherent PMFs, rather than separately rounded margins.
PMFS = {
    ("DRC", "cases"): {
        "anchor": "2026-08-01",
        "scenarios": (
            (0.280, 0.160, 0.070, 0.030, 0.010, 0.010),
            (0.450, 0.250, 0.110, 0.050, 0.020, 0.020),
            (0.600, 0.310, 0.150, 0.075, 0.035, 0.030),
            (0.710, 0.350, 0.180, 0.100, 0.045, 0.035),
            (0.820, 0.400, 0.210, 0.120, 0.055, 0.035),
        ),
    },
    ("DRC", "deaths"): {
        "anchor": "2026-08-01",
        "scenarios": (
            (0.400, 0.160, 0.100, 0.060, 0.040, 0.040),
            (0.550, 0.210, 0.150, 0.090, 0.050, 0.050),
            (0.700, 0.270, 0.200, 0.120, 0.055, 0.055),
            (0.800, 0.310, 0.230, 0.130, 0.070, 0.060),
            (0.900, 0.350, 0.260, 0.150, 0.080, 0.060),
        ),
    },
    ("Uganda", "cases"): {
        "anchor": "2026-07-28",
        "scenarios": (
            (0.220, 0.150, 0.040, 0.015, 0.005, 0.010),
            (0.350, 0.220, 0.075, 0.025, 0.010, 0.020),
            (0.500, 0.300, 0.110, 0.040, 0.020, 0.030),
            (0.650, 0.380, 0.150, 0.060, 0.025, 0.035),
            (0.800, 0.450, 0.200, 0.080, 0.030, 0.040),
        ),
    },
    ("Uganda", "deaths"): {
        "anchor": "2026-07-28",
        "scenarios": (
            (0.280, 0.160, 0.060, 0.025, 0.010, 0.025),
            (0.420, 0.230, 0.100, 0.040, 0.015, 0.035),
            (0.560, 0.300, 0.140, 0.060, 0.025, 0.035),
            (0.700, 0.370, 0.180, 0.075, 0.030, 0.045),
            (0.840, 0.430, 0.230, 0.095, 0.040, 0.045),
        ),
    },
}


def bounds(values: list[float]) -> dict[str, float]:
    return dict(zip(QUANTILES, values, strict=True))


def record(country: str, metric: str, anchor: str, quantity: str, horizon: int, values: list[float]) -> dict[str, str]:
    b = bounds(values)
    return {
        "forecast_date": FORECAST_DATE,
        "anchor_date": anchor,
        "current_week_ending": CURRENT_WEEK,
        "country": country,
        "metric": metric,
        "quantity": quantity,
        "horizon": str(horizon) if horizon == 0 else f"+{horizon}",
        "horizon_week_ending": HORIZON_DATES[horizon],
        "median": f"{b['median']:.3f}",
        "lo50": f"{b['lo50']:.3f}",
        "hi50": f"{b['hi50']:.3f}",
        "lo90": f"{b['lo90']:.3f}",
        "hi90": f"{b['hi90']:.3f}",
    }


def make_rows() -> list[dict[str, str]]:
    rows: list[dict[str, str]] = []
    for (country, metric), spec in PMFS.items():
        scenarios = spec["scenarios"]
        anchor = spec["anchor"]
        rows.append(record(country, metric, anchor, "unreported_this_week", 0, [s[0] for s in scenarios]))
        for h in range(1, 5):
            late = [s[h] for s in scenarios]
            still = [s[0] - sum(s[1 : h + 1]) for s in scenarios]
            rows.append(record(country, metric, anchor, "late_report_fraction", h, late))
            rows.append(record(country, metric, anchor, "still_unreported_fraction", h, still))
    return rows


def validate(rows: list[dict[str, str]]) -> None:
    assert len(rows) == 36
    fields = ("lo90", "lo50", "median", "hi50", "hi90")
    for row in rows:
        vals = [float(row[field]) for field in fields]
        assert all(0 <= x <= 1 for x in vals), row
        assert vals == sorted(vals), row

    for key, spec in PMFS.items():
        for scenario in spec["scenarios"]:
            unreported, *tail = scenario
            late, residual = tail[:4], tail[4]
            assert abs(unreported - (sum(late) + residual)) < 1e-10, (key, scenario)
            still = [unreported - sum(late[:h]) for h in range(1, 5)]
            assert all(a >= b for a, b in zip(still, still[1:])), (key, scenario)
            assert abs(still[-1] - residual) < 1e-10, (key, scenario)

    for country, metric in PMFS:
        group = [r for r in rows if r["country"] == country and r["metric"] == metric]
        assert len(group) == 9, (country, metric, len(group))


def output_path() -> Path:
    directory = ROOT / "forecasts" / "future_underreporting"
    directory.mkdir(parents=True, exist_ok=True)
    base = directory / f"{FORECAST_DATE}_full.csv"
    if not base.exists():
        return base
    version = 2
    while True:
        candidate = directory / f"{FORECAST_DATE}_full_v{version}.csv"
        if not candidate.exists():
            return candidate
        version += 1


def main() -> None:
    rows = make_rows()
    validate(rows)
    path = output_path()
    header = list(rows[0])
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=header)
        writer.writeheader()
        writer.writerows(rows)
    print(path)
    print(f"validated {len(rows)} rows")


if __name__ == "__main__":
    main()
