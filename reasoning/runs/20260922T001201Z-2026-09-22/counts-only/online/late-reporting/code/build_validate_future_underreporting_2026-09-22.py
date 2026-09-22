"""Build and validate the 2026-09-22 recoverable-reporting-delay forecast.

Inputs are transparent elicited delay PMFs documented in the accompanying note;
this script only formats them and enforces the requested arithmetic invariants.
"""
from __future__ import annotations

import csv
from datetime import date, timedelta
from pathlib import Path

FORECAST_DATE = "2026-09-22"
WEEK_END = date.fromisoformat("2026-09-20")
OUT = Path("forecasts/future_underreporting/2026-09-22_full.csv")
FIELDS = [
    "forecast_date", "anchor_date", "current_week_ending", "country", "metric",
    "quantity", "horizon", "horizon_week_ending", "median", "lo50", "hi50",
    "lo90", "hi90",
]

# P0, +1, +2, +3, +4, >+4.  The final component is the residual after +4.
PMF = {
    ("DRC", "cases"): ("2026-09-19", [0.715, 0.125, 0.055, 0.022, 0.010, 0.073]),
    ("DRC", "deaths"): ("2026-09-19", [0.625, 0.155, 0.085, 0.047, 0.023, 0.065]),
    ("Uganda", "cases"): ("2026-07-28", [0.003, 0.035, 0.085, 0.145, 0.165, 0.567]),
    ("Uganda", "deaths"): ("2026-07-28", [0.002, 0.025, 0.060, 0.115, 0.155, 0.643]),
}

# (lo50, hi50, lo90, hi90), keyed by country, metric, quantity, horizon.
INTERVALS = {
    ("DRC", "cases", "unreported_this_week", 0): (.240, .335, .180, .425),
    ("DRC", "cases", "late_report_fraction", 1): (.100, .150, .070, .190),
    ("DRC", "cases", "late_report_fraction", 2): (.040, .075, .020, .115),
    ("DRC", "cases", "late_report_fraction", 3): (.012, .035, .004, .065),
    ("DRC", "cases", "late_report_fraction", 4): (.004, .020, .001, .040),
    ("DRC", "cases", "still_unreported_fraction", 1): (.115, .225, .060, .325),
    ("DRC", "cases", "still_unreported_fraction", 2): (.070, .160, .030, .250),
    ("DRC", "cases", "still_unreported_fraction", 3): (.050, .135, .015, .220),
    ("DRC", "cases", "still_unreported_fraction", 4): (.040, .120, .010, .200),
    ("DRC", "deaths", "unreported_this_week", 0): (.320, .430, .250, .510),
    ("DRC", "deaths", "late_report_fraction", 1): (.125, .190, .090, .240),
    ("DRC", "deaths", "late_report_fraction", 2): (.060, .115, .030, .160),
    ("DRC", "deaths", "late_report_fraction", 3): (.030, .070, .012, .110),
    ("DRC", "deaths", "late_report_fraction", 4): (.012, .040, .003, .075),
    ("DRC", "deaths", "still_unreported_fraction", 1): (.160, .290, .090, .390),
    ("DRC", "deaths", "still_unreported_fraction", 2): (.090, .200, .035, .300),
    ("DRC", "deaths", "still_unreported_fraction", 3): (.050, .145, .015, .245),
    ("DRC", "deaths", "still_unreported_fraction", 4): (.030, .115, .006, .200),
    ("Uganda", "cases", "unreported_this_week", 0): (.990, .999, .978, .999),
    ("Uganda", "cases", "late_report_fraction", 1): (.010, .070, .002, .125),
    ("Uganda", "cases", "late_report_fraction", 2): (.040, .145, .010, .260),
    ("Uganda", "cases", "late_report_fraction", 3): (.070, .250, .020, .410),
    ("Uganda", "cases", "late_report_fraction", 4): (.080, .280, .020, .470),
    ("Uganda", "cases", "still_unreported_fraction", 1): (.900, .990, .780, .998),
    ("Uganda", "cases", "still_unreported_fraction", 2): (.760, .955, .560, .992),
    ("Uganda", "cases", "still_unreported_fraction", 3): (.560, .850, .360, .965),
    ("Uganda", "cases", "still_unreported_fraction", 4): (.380, .720, .190, .900),
    ("Uganda", "deaths", "unreported_this_week", 0): (.992, .999, .980, .999),
    ("Uganda", "deaths", "late_report_fraction", 1): (.006, .055, .001, .105),
    ("Uganda", "deaths", "late_report_fraction", 2): (.025, .110, .004, .210),
    ("Uganda", "deaths", "late_report_fraction", 3): (.050, .205, .012, .365),
    ("Uganda", "deaths", "late_report_fraction", 4): (.065, .270, .015, .450),
    ("Uganda", "deaths", "still_unreported_fraction", 1): (.925, .993, .820, .999),
    ("Uganda", "deaths", "still_unreported_fraction", 2): (.835, .975, .650, .996),
    ("Uganda", "deaths", "still_unreported_fraction", 3): (.690, .900, .460, .980),
    ("Uganda", "deaths", "still_unreported_fraction", 4): (.480, .790, .250, .940),
}


def row(country, metric, quantity, horizon, median):
    lo50, hi50, lo90, hi90 = INTERVALS[(country, metric, quantity, horizon)]
    return {
        "forecast_date": FORECAST_DATE,
        "anchor_date": PMF[(country, metric)][0],
        "current_week_ending": WEEK_END.isoformat(),
        "country": country,
        "metric": metric,
        "quantity": quantity,
        "horizon": "0" if horizon == 0 else f"+{horizon}",
        "horizon_week_ending": (WEEK_END + timedelta(days=7 * horizon)).isoformat(),
        "median": f"{median:.3f}", "lo50": f"{lo50:.3f}", "hi50": f"{hi50:.3f}",
        "lo90": f"{lo90:.3f}", "hi90": f"{hi90:.3f}",
    }


rows = []
for (country, metric), (_, p) in PMF.items():
    assert abs(sum(p) - 1) < 1e-12
    missing = 1 - p[0]
    rows.append(row(country, metric, "unreported_this_week", 0, missing))
    remaining = missing
    for h in range(1, 5):
        rows.append(row(country, metric, "late_report_fraction", h, p[h]))
        remaining -= p[h]
        rows.append(row(country, metric, "still_unreported_fraction", h, remaining))

with OUT.open("w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=FIELDS)
    writer.writeheader()
    writer.writerows(rows)

# Re-read the artifact: format, ranges, interval ordering, and median coherence.
with OUT.open(newline="") as f:
    check = list(csv.DictReader(f))
assert len(check) == 36 and list(check[0]) == FIELDS
for r in check:
    values = [float(r[k]) for k in ("lo90", "lo50", "median", "hi50", "hi90")]
    assert 0 <= values[0] <= values[1] <= values[2] <= values[3] <= values[4] <= 1
for country, metric in PMF:
    subset = [r for r in check if r["country"] == country and r["metric"] == metric]
    headline = float(next(r["median"] for r in subset if r["quantity"] == "unreported_this_week"))
    late = [float(next(r["median"] for r in subset if r["quantity"] == "late_report_fraction" and r["horizon"] == f"+{h}")) for h in range(1, 5)]
    still = [float(next(r["median"] for r in subset if r["quantity"] == "still_unreported_fraction" and r["horizon"] == f"+{h}")) for h in range(1, 5)]
    assert abs(headline - sum(late) - still[-1]) <= .001
    assert all(abs(still[h] - (headline - sum(late[:h + 1]))) <= .001 for h in range(4))
    assert all(still[h] >= still[h + 1] for h in range(3))
print(f"validated {OUT} ({len(check)} rows)")
