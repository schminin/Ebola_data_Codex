"""Write and validate the 28 July 2026 reporting-delay cohort nowcast."""
import csv
from pathlib import Path

OUT = Path("/work/forecasts/future_underreporting/2026-07-28_full.csv")
HEAD = [
    "forecast_date", "anchor_date", "current_week_ending", "country", "metric",
    "quantity", "horizon", "horizon_week_ending", "median", "lo50", "hi50",
    "lo90", "hi90",
]
WEEKS = {0: "2026-07-26", 1: "2026-08-02", 2: "2026-08-09", 3: "2026-08-16", 4: "2026-08-23"}

# Each vector is [lo90, lo50, median, hi50, hi90], representing correlated
# evidence-calibrated delay-PMF scenarios.  Values are fractions of the true
# occurrence-week cohort; residual is still absent after four weeks.
SCENARIOS = {
    ("DRC", "cases"): {
        "anchor": "2026-07-25", "late": [[.180, .240, .300, .340, .370], [.070, .100, .140, .180, .220], [.025, .045, .070, .090, .115], [.010, .020, .035, .045, .055]], "residual": [.015, .025, .035, .035, .040],
    },
    ("DRC", "deaths"): {
        "anchor": "2026-07-25", "late": [[.180, .230, .280, .310, .340], [.100, .140, .180, .220, .250], [.055, .080, .110, .130, .150], [.030, .045, .060, .065, .070]], "residual": [.035, .035, .050, .055, .070],
    },
    ("Uganda", "cases"): {
        "anchor": "2026-07-21", "late": [[.100, .160, .220, .290, .370], [.025, .045, .070, .100, .130], [.010, .020, .025, .040, .060], [.005, .010, .010, .020, .025]], "residual": [.020, .025, .035, .050, .065],
    },
    ("Uganda", "deaths"): {
        "anchor": "2026-07-21", "late": [[.110, .170, .235, .310, .390], [.030, .060, .095, .140, .180], [.010, .025, .040, .060, .075], [.005, .010, .015, .025, .030]], "residual": [.025, .035, .035, .045, .065],
    },
}

def ordered(values):
    """Return values in CSV order: median, lo50, hi50, lo90, hi90."""
    return [values[2], values[1], values[3], values[0], values[4]]

rows = []
for (country, metric), spec in SCENARIOS.items():
    late = spec["late"]
    residual = spec["residual"]
    unreported = [sum(late[k][i] for k in range(4)) + residual[i] for i in range(5)]
    rows.append(["2026-07-28", spec["anchor"], WEEKS[0], country, metric,
                 "unreported_this_week", "0", WEEKS[0], *ordered(unreported)])
    cumulative = [0.0] * 5
    for h in range(1, 5):
        l = late[h - 1]
        rows.append(["2026-07-28", spec["anchor"], WEEKS[0], country, metric,
                     "late_report_fraction", f"+{h}", WEEKS[h], *ordered(l)])
        cumulative = [cumulative[i] + l[i] for i in range(5)]
        still = [unreported[i] - cumulative[i] for i in range(5)]
        rows.append(["2026-07-28", spec["anchor"], WEEKS[0], country, metric,
                     "still_unreported_fraction", f"+{h}", WEEKS[h], *ordered(still)])

with OUT.open("w", newline="") as f:
    writer = csv.writer(f, lineterminator="\n")
    writer.writerow(HEAD)
    for row in rows:
        writer.writerow(row[:8] + [f"{float(v):.3f}" for v in row[8:]])

# Mechanical self-checks requested by the task.
assert len(rows) == 36
with OUT.open(newline="") as f:
    data = list(csv.DictReader(f))
assert list(data[0]) == HEAD and len(data) == 36
for r in data:
    vals = [float(r[x]) for x in ("lo90", "lo50", "median", "hi50", "hi90")]
    assert 0 <= vals[0] <= vals[1] <= vals[2] <= vals[3] <= vals[4] <= 1
for country, metric in SCENARIOS:
    group = [r for r in data if r["country"] == country and r["metric"] == metric]
    assert len(group) == 9
    u = float(next(r["median"] for r in group if r["quantity"] == "unreported_this_week"))
    late_medians = [float(next(r["median"] for r in group if r["quantity"] == "late_report_fraction" and r["horizon"] == f"+{h}")) for h in range(1, 5)]
    still = [float(next(r["median"] for r in group if r["quantity"] == "still_unreported_fraction" and r["horizon"] == f"+{h}")) for h in range(1, 5)]
    assert abs(u - sum(late_medians) - still[-1]) <= .001
    assert all(abs(still[h - 1] - (u - sum(late_medians[:h]))) <= .001 for h in range(1, 5))
    assert all(still[h] <= still[h - 1] for h in range(1, 4))
print(f"wrote {OUT} ({len(data)} rows); validation passed")
