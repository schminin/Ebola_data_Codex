#!/usr/bin/env python3
"""Write and validate the 2026-08-03 recoverable reporting-delay nowcast.

The five profiles are ordered 90% low, 50% low, median, 50% high, and
90% high.  Each consists of incremental late-report masses for +1..+4 and
the residual still absent after +4, all as shares of the true cohort.
"""

from __future__ import annotations

import csv
from datetime import date, timedelta
from pathlib import Path


FORECAST_DATE = "2026-08-03"
CURRENT_WEEK_ENDING = date(2026, 8, 2)
OUT = Path("forecasts/future_underreporting/2026-08-03_full.csv")
FIELDS = [
    "forecast_date", "anchor_date", "current_week_ending", "country",
    "metric", "quantity", "horizon", "horizon_week_ending", "median",
    "lo50", "hi50", "lo90", "hi90",
]
SCENARIOS = ("lo90", "lo50", "median", "hi50", "hi90")

# Values: [late +1, late +2, late +3, late +4, still missing after +4].
# They are elicited from the current frozen report-date series, not imported
# disease-specific numerical delay parameters.
PROFILES = {
    ("DRC", "cases"): {
        "anchor": "2026-08-01",
        "lo90":  [.120, .070, .035, .018, .035],
        "lo50":  [.150, .090, .045, .023, .052],
        "median":[.180, .110, .060, .030, .070],
        "hi50":  [.220, .140, .080, .042, .095],
        "hi90":  [.280, .190, .120, .065, .145],
    },
    ("DRC", "deaths"): {
        "anchor": "2026-08-01",
        "lo90":  [.130, .085, .045, .025, .045],
        "lo50":  [.160, .105, .060, .032, .060],
        "median":[.190, .130, .080, .045, .075],
        "hi50":  [.235, .170, .110, .065, .105],
        "hi90":  [.290, .220, .150, .095, .155],
    },
    ("Uganda", "cases"): {
        "anchor": "2026-07-28",
        "lo90":  [.150, .105, .065, .030, .075],
        "lo50":  [.185, .130, .080, .040, .095],
        "median":[.220, .160, .100, .055, .115],
        "hi50":  [.270, .205, .135, .080, .155],
        "hi90":  [.300, .235, .155, .095, .175],
    },
    ("Uganda", "deaths"): {
        "anchor": "2026-07-28",
        "lo90":  [.155, .120, .075, .045, .100],
        "lo50":  [.185, .150, .095, .055, .120],
        "median":[.220, .180, .120, .070, .120],
        "hi50":  [.255, .210, .140, .085, .145],
        "hi90":  [.285, .235, .160, .100, .190],
    },
}


def ordered(v):
    """Return output quantiles in the specified column order."""
    return [v["median"], v["lo50"], v["hi50"], v["lo90"], v["hi90"]]


def validate_profile(profile):
    for values in zip(*(profile[s] for s in SCENARIOS)):
        assert all(0 <= x <= 1 for x in values), values
        assert list(values) == sorted(values), values
    for scenario in SCENARIOS:
        masses = profile[scenario]
        total = sum(masses)
        assert 0 < total < 1, (scenario, total)
        remaining = total
        for late in masses[:4]:
            remaining -= late
            assert -1e-9 <= remaining <= 1
        assert abs(remaining - masses[4]) < 1e-9


def main():
    rows = []
    for (country, metric), profile in PROFILES.items():
        validate_profile(profile)
        unreported = {s: sum(profile[s]) for s in SCENARIOS}
        rows.append({
            "forecast_date": FORECAST_DATE, "anchor_date": profile["anchor"],
            "current_week_ending": str(CURRENT_WEEK_ENDING), "country": country,
            "metric": metric, "quantity": "unreported_this_week", "horizon": "0",
            "horizon_week_ending": str(CURRENT_WEEK_ENDING),
            **dict(zip(("median", "lo50", "hi50", "lo90", "hi90"), ordered(unreported))),
        })
        for k in range(1, 5):
            horizon_date = CURRENT_WEEK_ENDING + timedelta(days=7 * k)
            late = {s: profile[s][k - 1] for s in SCENARIOS}
            still = {s: sum(profile[s][k:]) for s in SCENARIOS}
            common = {
                "forecast_date": FORECAST_DATE, "anchor_date": profile["anchor"],
                "current_week_ending": str(CURRENT_WEEK_ENDING), "country": country,
                "metric": metric, "horizon": f"+{k}",
                "horizon_week_ending": str(horizon_date),
            }
            rows.append({**common, "quantity": "late_report_fraction",
                         **dict(zip(("median", "lo50", "hi50", "lo90", "hi90"), ordered(late)))})
            rows.append({**common, "quantity": "still_unreported_fraction",
                         **dict(zip(("median", "lo50", "hi50", "lo90", "hi90"), ordered(still)))})

    assert len(rows) == 36
    for row in rows:
        for key in ("median", "lo50", "hi50", "lo90", "hi90"):
            assert 0 <= row[key] <= 1
        assert row["lo90"] <= row["lo50"] <= row["median"] <= row["hi50"] <= row["hi90"]

    # Verify median coherence and monotone cumulative missingness after rounding.
    for country, metric in PROFILES:
        sub = [r for r in rows if r["country"] == country and r["metric"] == metric]
        u = next(r["median"] for r in sub if r["quantity"] == "unreported_this_week")
        late = [next(r["median"] for r in sub if r["quantity"] == "late_report_fraction" and r["horizon"] == f"+{k}") for k in range(1, 5)]
        still = [next(r["median"] for r in sub if r["quantity"] == "still_unreported_fraction" and r["horizon"] == f"+{k}") for k in range(1, 5)]
        assert abs(u - sum(late) - still[-1]) < 0.0005
        assert all(abs(still[k - 1] - (u - sum(late[:k]))) < 0.0005 for k in range(1, 5))
        assert still == sorted(still, reverse=True)

    with OUT.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        for row in rows:
            writer.writerow({k: f"{v:.3f}" if isinstance(v, float) else v for k, v in row.items()})
    print(f"wrote {OUT} with {len(rows)} rows")


if __name__ == "__main__":
    main()
